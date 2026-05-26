from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import sqlalchemy
from elasticsearch import Elasticsearch

# KONEKSI: Langsung ke database 'airflow'
# Ganti 'airflow' menjadi 'postgres'
DB_CONN = "postgresql://airflow:airflow@postgres:5432/postgres"
ES_CONN = "http://elasticsearch:9200"

def fetch_from_postgres(**kwargs):
    csv_path = "/opt/airflow/dags/P2M3_gugun_gunawan_data_raw.csv"
    
    # Tambahkan parameter encoding='latin-1' atau 'cp1252'
    # Kebanyakan file CSV dari Excel/Windows cocok dengan 'latin-1'
    try:
        df = pd.read_csv(csv_path, encoding='latin-1')
    except:
        # Alternatif kedua kalau latin-1 masih error
        df = pd.read_csv(csv_path, encoding='cp1252')
        
    kwargs['ti'].xcom_push(key='data_json', value=df.to_json())
    print(f"Berhasil membaca {len(df)} baris data!")

def clean_data(**kwargs):
    json_data = kwargs['ti'].xcom_pull(task_ids='fetch_from_pg', key='data_json')
    df = pd.read_json(json_data)
    df.drop_duplicates(inplace=True)
    if 'company_name' in df.columns:
        df['company_name'] = df['company_name'].astype(str).str.lower()
    
    kwargs['ti'].xcom_push(key='clean_data_json', value=df.to_json())

def post_to_es(**kwargs):
    # 1. Tarik data bersih
    json_data = kwargs['ti'].xcom_pull(task_ids='clean_data', key='clean_data_json')
    df = pd.read_json(json_data)
    
    # 2. Setup koneksi
    es = Elasticsearch(['http://elasticsearch:9200'])
    
    # 3. Hapus index lama jika ada
    index_name = 'table_m3_index'
    if es.indices.exists(index=index_name):
        es.indices.delete(index=index_name)
    
    # 4. Kirim data
    for i, row in df.iterrows():
        doc = row.to_dict()
        # Ganti 'document' menjadi 'body' agar kompatibel dengan versi Elasticsearch 7.x
        es.index(index=index_name, id=int(i), body=doc)
        
    print(f"Berhasil kirim {len(df)} data ke Elasticsearch!")
    
with DAG(
    dag_id='P2M3_gugun_gunawan_DAG',
    start_date=datetime(2024, 11, 1), 
    schedule_interval='10,20,30 9 * * 6', 
    catchup=False
    
) as dag:

    fetch_task = PythonOperator(task_id='fetch_from_pg', python_callable=fetch_from_postgres)
    clean_task = PythonOperator(task_id='clean_data', python_callable=clean_data)
    post_task = PythonOperator(task_id='post_to_es', python_callable=post_to_es)

    fetch_task >> clean_task >> post_task