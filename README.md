# Analisis Strategi Pasar & Spesifikasi Smartphone Global

## Repository Outline
1. dags/P2M3_gugun_gunawan_DAG.py - Skrip utama otomatisasi pipeline ETL (dari CSV ke Elasticsearch menggunakan Apache Airflow).
2. notebooks/P2M3_gugun_gunawan_EDA.ipynb -Notebook analisis data mendalam, visualisasi, dan ekstraksi insight.
3. data/p2m3_gugun_gunawan_data_clean.csv - Dataset yang telah melalui proses data cleaning dan siap dianalisis.
4. images/ - FKumpulan visualisasi dashboard dan hasil eksekusi pipeline..
5. README.md - Dokumentasi project ini.
6. P2M3_gugun_gunawan_ddl.txt: Definisi struktur tabel database (DDL).
7. P2M3_gugun_gunawan_conceptual.txt: Analisis konsep dan kerangka logika proyek.


## Problem Background
Pasar smartphone global menunjukkan variasi harga yang signifikan yang dipengaruhi oleh kebijakan impor, pajak, dan strategi distribusi regional. Selain itu, kompleksitas spesifikasi teknis (seperti kapasitas baterai, resolusi kamera, dan prosesor) seringkali menyulitkan konsumen dalam melakukan perbandingan harga yang objektif. Proyek ini hadir untuk menyederhanakan kompleksitas tersebut dengan mengotomatisasi pengolahan data dan menyajikan analisis komparatif yang tajam.

## Project Output
1. Automated ETL Pipeline: Pipeline data yang efisien menggunakan Apache Airflow untuk sinkronisasi data ke Elasticsearch.
2. Exploratory Data Analysis (EDA): Visualisasi data komprehensif yang menyoroti tren harga, pemetaan segmen pasar, dan korelasi spesifikasi teknis terhadap price positioning.

## Data
Data yang digunakan bersumber dari dataset spesifikasi smartphone global.
- Total Baris: [Masukkan jumlah baris, misal: 915]
- Total Kolom: [Masukkan jumlah kolom]
- Karakteristik: Dataset mencakup atribut model, dimensi, kemampuan kamera, prosesor, kapasitas baterai, hingga harga peluncuran di berbagai wilayah (USA, China, Dubai, dll). Data telah melalui tahap data wrangling untuk menangani missing values dan outliers.

## Method
- ETL Process: Menggunakan Python untuk pembersihan data (data cleaning) dan otomatisasi indexing ke Elasticsearch.
- Analysis: Menggunakan metode statistik deskriptif dan visualisasi data untuk mengevaluasi distribusi harga dan korelasi antar variabel (spesifikasi vs harga).

## Stacks
- Bahasa: Python 3.9+
- Pipeline: Apache Airflow
- Database: Elasticsearch, PostgreSQL (untuk penyimpanan DDL)
- Library Python: - pandas (Data manipulation)
    - matplotlib & seaborn (Data visualization)
    - elasticsearch (Client library)

## Reference
http://localhost:5601/app/dashboards#/view/6d389090-5780-11f1-a580-3fcd258f6585?_g=(filters:!(),refreshInterval:(pause:!t,value:0),time:(from:now-1y,to:now))&_a=(description:'Visualisasi%20ini%20memetakan%20rata-rata%20harga%20peluncuran%20smartphone%20dalam%20USD%20untuk%20setiap%20produsen.%20Tujuannya%20adalah%20untuk%20mengelompokkan%20brand%20berdasarkan%20strategi%20penetapan%20harga%20mereka,%20guna%20membedakan%20antara%20brand%20yang%20berfokus%20pada%20segmen%20premium,%20menengah,%20atau%20ekonomis',filters:!(),fullScreenMode:!f,options:(hidePanelTitles:!f,useMargins:!t),query:(language:kuery,query:''),tags:!(),timeRestore:!f,title:'Segmentasi%20Harga%20Rata-rata%20per%20Merek',viewMode:edit)
---
