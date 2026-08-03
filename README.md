# 🚀 End-to-End Crypto Batch Data Pipeline (MT5 to PostgreSQL)

Proyek ini adalah implementasi **Medallion Data Architecture (Bronze, Silver, Gold)** menggunakan Python dan PostgreSQL untuk mengunduh, membersihkan, dan menganalisis data historis harga Crypto (*BTC/USD*) secara otomatis dari platform MetaTrader 5 dengan broker(Nozax).

---

## 🏗️ Architecture Diagram

```
[ MetaTrader 5 API ]
        │
        ▼ (Extract)
 🥉 BRONZE LAYER  ──> Local Storage (`data/bronze/*.parquet`)
        │
        ▼ (Transform & Clean)
 🥈 SILVER LAYER  ──> PostgreSQL Table (`silver_crypto_rates`)
        │
        ▼ (Analytics & SQL Window Functions)
 🥇 GOLD LAYER    ──> PostgreSQL View (`gold_crypto_technical_indicators`)
```

## 🛠️ Tech Stack
Language: Python 3.14

Extraction: MetaTrader 5 API

Data Processing & Storage: Pandas, PyArrow (Parquet)

Database & Warehousing: PostgreSQL (via SQLAlchemy & Psycopg2)

Database Management: pgAdmin 4

SQL Techniques: Common Table Expressions (CTE), Window Functions (AVG() OVER, LAG() OVER), Views.

## 💎 Data Pipeline Layers (Medallion Architecture)
---

🥉 **1. Bronze Layer (Raw Data)**
   * Script: extract.py
   * Fungsi: Menyedot 500 candlestick H1 (Hourly) terbaru pasangan BTCUSD dari broker Nozax.
   * Output: Disimpan dalam format kompresi modern .parquet di folder data/bronze btc_raw_<YYYY-MM-DD>.parquet.

---

🥈 **2. Silver Layer (Cleaned & Validated Data)**
  * Script: transform_to_silver.py
  * Fungsi:
   * Membaca file .parquet terbaru.
   * Menghapus baris duplikat berdasarkan timestamp time.
   * Membuang baris yang bernilai NULL pada harga penutupan (close).
   * Melakukan type casting dari Unsigned Integer (uint64) ke Signed Integer (int64) agar kompatibel dengan PostgreSQL.
   * Menambahkan metadata pipeline (ingested_at).
  * Output: Dimuat (loaded) ke tabel PostgreSQL: silver_crypto_rates.

---

🥇 **3. Gold Layer (Data Mart / Analytics)**
  * Artifact: PostgreSQL View (gold_crypto_technical_indicators)
  * Fungsi:
   * Menghitung Simple Moving Average 20 jam (SMA_20) & SMA 50 jam (SMA_50) menggunakan SQL Window Functions.
   * Membentuk sinyal trading otomatis (BULLISH 🚀, BEARISH 🔻, NEUTRAL ➖).
   * Menghitung persentase perubahan harga per jam (Hourly Return %).

   ---

## 🚀 Cara Menjalankan Pipeline
---
**1. Prerequisites**

Pastikan Python dan PostgreSQL sudah terinstall dan berjalan di komputer.

Install library Python yang dibutuhkan:

*Bash*
```
pip install MetaTrader5 pandas pyarrow sqlalchemy psycopg2-binary
```
---

**2. Setup Database**

Buat database bernama cryptobtc_db di PostgreSQL-mu (lewat pgAdmin/psql):

*SQL*
```
CREATE DATABASE cryptobtc_db;
```

---

**3. Run Automated Pipeline**

Cukup jalankan satu file master script:

*Bash*
```
python main.py
```

---

## 4. Create Gold Layer View

Buka Query Tool di pgAdmin pada database ***cryptobtc_db***, lalu jalankan query pembuat view yang ada di file SQL proyek ini.

---
---
# 👨‍💻 Author = ADITYA MAULANA


# 💼 Role = Data Engineer
---
---