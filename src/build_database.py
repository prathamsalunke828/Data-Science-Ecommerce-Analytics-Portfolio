"""Build a portable SQLite database for the SQL project."""
from pathlib import Path
import sqlite3
import pandas as pd
from .data_cleaning import prepare_dataset

def build(input_path, db_path, item_cap=200000):
    df,_=prepare_dataset(input_path); s=df.loc[df["IsSale"]].copy(); s["customer_id"]=s["Customer ID"].astype("Int64").astype("string")
    products=s.groupby("StockCode",as_index=False).agg(description=("Description","first"),unit_price=("Price","median")).rename(columns={"StockCode":"stock_code"})
    customers=s.dropna(subset=["customer_id"]).groupby("customer_id",as_index=False).agg(country=("Country","first"))
    orders=s.groupby("Invoice",as_index=False).agg(customer_id=("customer_id","first"),invoice_date=("InvoiceDate","min"),revenue=("Revenue","sum"))
    items=s[["Invoice","StockCode","Quantity","Price","Revenue"]].head(item_cap).rename(columns={"Invoice":"invoice","StockCode":"stock_code","Quantity":"quantity","Price":"unit_price","Revenue":"revenue"})
    db=Path(db_path); db.parent.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(db) as con:
        products.to_sql("products",con,if_exists="replace",index=False); customers.to_sql("customers",con,if_exists="replace",index=False); orders.to_sql("orders",con,if_exists="replace",index=False); items.to_sql("order_items",con,if_exists="replace",index=False)
        con.executescript("CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id); CREATE INDEX IF NOT EXISTS idx_items_invoice ON order_items(invoice); CREATE INDEX IF NOT EXISTS idx_items_stock ON order_items(stock_code);")
    return {"products":len(products),"customers":len(customers),"orders":len(orders),"order_items":len(items)}
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--input",required=True); p.add_argument("--db",required=True); args=p.parse_args(); print(build(args.input,args.db))
