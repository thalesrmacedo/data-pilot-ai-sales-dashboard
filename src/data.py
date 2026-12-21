from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "processed" / "sales_clean.csv"

def load_sales():
    df = pd.read_csv(DATA_FILE, sep=";", decimal=",", parse_dates=["data"])
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    return df
