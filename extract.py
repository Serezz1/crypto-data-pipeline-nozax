import os
from datetime import datetime
import MetaTrader5 as mt5
import pandas as pd

# 1. Koneksi ke MT5 Nozax
if not mt5.initialize():
    print("Gagal terhubung ke MT5, error code =", mt5.last_error())
    quit()

# 2. Ambil Data BTC timeframe H1
symbol = "BTCUSD"
timeframe = mt5.TIMEFRAME_H1
rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, 500)

# Putus koneksi
mt5.shutdown()

# 3. Ubah ke Dataframe
df = pd.DataFrame(rates)
df["time"] = pd.to_datetime(df["time"], unit="s")

# 4. SIMPAN KE BRONZE LAYER 
# -------------------------------------------------------------

output_folder = "data/bronze"
os.makedirs(output_folder, exist_ok=True)

today_str = datetime.now().strftime("%Y-%m-%d")
file_path = f"{output_folder}/btc_raw_{today_str}.parquet"

# Simpan dataframe ke file Parquet
df.to_parquet(file_path, index=False)

print(f"✅ SUKSES! Bronze data berhasil disimpan ke: {file_path}")