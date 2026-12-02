"""
Gaza Project - WFP Food Prices Pipeline (ETL)
Extract : HDX API -> raw/
Transform: clean units + monthly median per region/item
Load    : SQL Server + clean.db
Log     : pipeline_log table + pipeline_runs.txt
"""
import os, re, sqlite3, traceback
from datetime import datetime
from urllib.parse import quote_plus
import requests
import pandas as pd
import sqlalchemy as sa

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
DATASET = "wfp-food-prices-for-state-of-palestine"
CONN_STR = ("DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost\\SQLEXPRESS;"
            "DATABASE=GazaProjectDB;Trusted_Connection=yes;TrustServerCertificate=yes;")
engine = sa.create_engine("mssql+pyodbc:///?odbc_connect=" + quote_plus(CONN_STR), fast_executemany=True)


def extract():
    r = requests.get("https://data.humdata.org/api/3/action/package_show",
                     params={"id": DATASET}, timeout=60)
    r.raise_for_status()
    pkg = r.json()["result"]
    csvs = [x for x in pkg["resources"] if x["format"].upper() == "CSV"]
    res = next((x for x in csvs if "price" in x["name"].lower()), csvs[0])
    os.makedirs("raw", exist_ok=True)
    path = f"raw/wfp_prices_{datetime.now():%Y-%m-%d}.csv"
    d = requests.get(res["url"], timeout=120)
    d.raise_for_status()
    with open(path, "wb") as f:
        f.write(d.content)
    raw = pd.read_csv(path, low_memory=False)
    raw = raw[~raw["date"].astype(str).str.startswith("#")]   # drop HXL row
    return raw, pkg.get("metadata_modified", "")[:10]


def parse_unit(u):
    u = str(u).strip()
    if u.lower() == "cubic meter":
        return 1.0, "m3"
    m = re.search(r"([\d.]*)\s*(KG|G|L)\b", u.upper())
    if not m:
        return None, None
    qty = float(m.group(1)) if m.group(1) else 1.0
    if m.group(2) == "G":
        return qty / 1000, "KG"
    return qty, m.group(2)


def transform(raw):
    df = raw.drop(columns=["pricetype", "priceflag", "currency"], errors="ignore").copy()
    df["date"] = pd.to_datetime(df["date"])
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["usdprice"] = pd.to_numeric(df["usdprice"], errors="coerce")
    parsed = df["unit"].apply(parse_unit)
    df["qty"] = parsed.str[0]
    df["base_unit"] = parsed.str[1]
    df = df.dropna(subset=["qty", "price"])
    df["price_per_unit"] = df["price"] / df["qty"]
    df["usd_per_unit"] = df["usdprice"] / df["qty"]
    return (df.groupby(["admin1", "date", "category", "commodity", "base_unit"])
              .agg(price_per_unit=("price_per_unit", "median"),
                   usd_per_unit=("usd_per_unit", "median"),
                   n_markets=("market", "nunique"))
              .reset_index()
              .rename(columns={"admin1": "Region"}))


def quality_checks(food):
    assert len(food) > 9000, f"too few rows: {len(food)}"
    assert food["price_per_unit"].notna().all(), "missing prices"
    assert (food["price_per_unit"] > 0).all(), "zero or negative prices"


def ensure_log_columns():
    with engine.begin() as c:
        c.exec_driver_sql("IF OBJECT_ID('pipeline_log') IS NOT NULL AND COL_LENGTH('pipeline_log','error') IS NULL "
                          "ALTER TABLE pipeline_log ADD error NVARCHAR(1000) NULL")


def load(food, raw, source_modified):
    old_max = pd.read_sql("SELECT MAX(date) AS d FROM fact_food_prices", engine, parse_dates=["d"])["d"].iloc[0]
    new_months = food.loc[food["date"] > old_max, "date"].dt.strftime("%Y-%m").nunique()
    food.to_sql("fact_food_prices", engine, if_exists="replace", index=False)
    with sqlite3.connect("clean.db") as con:
        food.to_sql("fact_food_prices", con, if_exists="replace", index=False)
    return write_log("success", source_modified, len(raw), len(food), food["date"].max(), new_months)


def write_log(status, source_modified=None, rows_raw=None, rows_clean=None,
              latest_date=None, new_months=None, error=None):
    log = pd.DataFrame([{"run_time": datetime.now(), "source_last_modified": source_modified,
                         "rows_raw": rows_raw, "rows_clean": rows_clean, "latest_date": latest_date,
                         "new_months": new_months, "status": status, "error": error}])
    log.to_sql("pipeline_log", engine, if_exists="append", index=False)
    return log


if __name__ == "__main__":
    print(f"[{datetime.now():%Y-%m-%d %H:%M}] Pipeline started")
    try:
        ensure_log_columns()
        raw, modified = extract()
        food = transform(raw)
        quality_checks(food)
        log = load(food, raw, modified)
        print(log.T.to_string())
        print("RESULT: OK")
    except Exception as e:
        print("RESULT: FAILED ->", e)
        traceback.print_exc()
        try:
            write_log("failed", error=str(e)[:1000])
        except Exception:
            print("Could not write failure to pipeline_log")
