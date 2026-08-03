import subprocess
import sys
import time

def run_pipeline():
    print("=" * 50)
    print("🚀 [START] PIPELINE DATA CRYPTO BITCOINvsUSD...")
    print("=" * 50)
    
    
    print("\n📥 [STEP 1/2] Menjalankan Extraction & Ingestion ke Bronze Layer...")
    result_extract = subprocess.run([sys.executable, "extract.py"])
    
    if result_extract.returncode != 0:
        print("❌ ERROR: Tahap Extraction gagal. Pipeline dihentikan.")
        return

    time.sleep(2)

    print("\n🧹 [STEP 2/2] Menjalankan Cleaning & Loading ke Silver Layer...")
    result_transform = subprocess.run([sys.executable, "transform_to_silver.py"])
    
    if result_transform.returncode != 0:
        print("❌ ERROR: Tahap Transformasi gagal.")
        return

    print("\n" + "=" * 50)
    print("🎉 [FINISH] PIPELINE BERHASIL DIJALANKAN!")
    print("=" * 50)

if __name__ == "__main__":
    run_pipeline()