import os
import glob
from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine

# 1. KONEKSI KE POSTGRESQL
DB_USER = "postgres"
DB_PASS = "230307"  
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "cryptobtc_db"  

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)


def get_latest_bronze_file():
    """Mengambil file di folder data/bronze"""
    list_of_files = glob.glob("data/bronze/*.parquet")
    if not list_of_files:
        raise FileNotFoundError("Tidak ada file parquet di folder data/bronze!")
    latest_file = max(list_of_files, key=os.path.getctime)
    return latest_file


def run_silver_pipeline():
    # 2. READ
    file_path = get_latest_bronze_file()
    print(f"📖 Membaca file Bronze: {file_path}")
    df = pd.read_parquet(file_path)

    # 3. CLEAN & VALIDATE
    initial_rows = len(df)

    df = df.drop_duplicates(subset=["time"])
    df = df.dropna(subset=["close"])

    for col in df.columns:
        if df[col].dtype == 'uint64':
            df[col] = df[col].astype('int64')
            
    df["ingested_at"] = datetime.now()

    cleaned_rows = len(df)
    print(
        f"🧹 Pembersihan selesai: {initial_rows - cleaned_rows} baris duplikat/invalid dibuang."
    )

    # 4. LOAD
    table_name = "silver_crypto_rates"

    df.to_sql(table_name, engine, if_exists="append", index=False)

    print(
        f"✅ SUKSES! {cleaned_rows} baris data berhasil dimuat ke PostgreSQL tabel '{table_name}'."
    )


if __name__ == "__main__":
    run_silver_pipeline()