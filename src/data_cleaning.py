"""Reusable loading and cleaning functions for Online Retail II."""
from pathlib import Path
import pandas as pd

EXPECTED_COLUMNS = ["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"]

def load_online_retail(path: str | Path) -> pd.DataFrame:
    """Load both workbook sheets and add a source-year column."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    sheets = pd.read_excel(path, sheet_name=None)
    frames=[]
    for sheet, frame in sheets.items():
        missing=set(EXPECTED_COLUMNS)-set(frame.columns)
        if missing: raise ValueError(f"Missing columns in {sheet}: {sorted(missing)}")
        frame=frame.copy(); frame["SourceSheet"]=sheet
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)

def clean_online_retail(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Standardize types and create explicit sale/return/cancellation flags.

    Rows with missing customer IDs are retained for product and country analysis.
    Rows with missing descriptions are retained because StockCode remains usable.
    """
    df=raw.copy()
    before=len(df)
    df["Invoice"] = df["Invoice"].astype(str).str.strip()
    df["StockCode"] = df["StockCode"].astype(str).str.strip()
    df["Description"] = df["Description"].astype("string").str.strip()
    df["Country"] = df["Country"].astype("string").str.strip()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    for col in ["Quantity", "Price", "Customer ID"]:
        df[col]=pd.to_numeric(df[col], errors="coerce")
    df["Customer ID"] = df["Customer ID"].astype("Int64")
    df["Revenue"] = df["Quantity"] * df["Price"]
    df["IsCancellation"] = df["Invoice"].str.upper().str.startswith("C")
    df["IsReturn"] = df["Quantity"] < 0
    df["IsSale"] = (~df["IsCancellation"]) & (df["Quantity"] > 0) & (df["Price"] >= 0)
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype("string")
    duplicate_count=int(df.duplicated().sum())
    invalid_date=int(df["InvoiceDate"].isna().sum())
    valid=df.dropna(subset=["InvoiceDate","Invoice","StockCode","Quantity","Price"]).copy()
    valid=valid.drop_duplicates().reset_index(drop=True)
    info={"raw_rows":before,"deduplicated_rows":len(valid),"exact_duplicate_rows":duplicate_count,"invalid_date_rows":invalid_date,"missing_customer_id_rows":int(valid["Customer ID"].isna().sum()),"missing_description_rows":int(valid["Description"].isna().sum()),"cancellation_rows":int(valid["IsCancellation"].sum()),"return_rows":int(valid["IsReturn"].sum()),"sale_rows":int(valid["IsSale"].sum())}
    return valid, info

def prepare_dataset(path: str | Path):
    return clean_online_retail(load_online_retail(path))
