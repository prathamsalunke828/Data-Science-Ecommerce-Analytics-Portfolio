"""Business metrics for the Online Retail II portfolio."""
from pathlib import Path
import pandas as pd
from .data_cleaning import prepare_dataset

def sales_only(df): return df.loc[df["IsSale"]].copy()
def monthly_revenue(df): return sales_only(df).groupby("YearMonth", observed=True)["Revenue"].agg(Revenue="sum", Orders="nunique", Units="sum").reset_index()
def top_products(df, n=10): return sales_only(df).groupby(["StockCode","Description"], dropna=False, as_index=False).agg(Revenue=("Revenue","sum"), Units=("Quantity","sum"), Orders=("Invoice","nunique")).sort_values("Revenue", ascending=False).head(n)
def country_sales(df, n=15): return sales_only(df).groupby("Country", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("Invoice","nunique"), Customers=("Customer ID","nunique")).sort_values("Revenue", ascending=False).head(n)
def customer_summary(df): return sales_only(df).dropna(subset=["Customer ID"]).groupby("Customer ID").agg(Revenue=("Revenue","sum"), Orders=("Invoice","nunique"), Units=("Quantity","sum"), LastPurchase=("InvoiceDate","max")).reset_index()
def describe_business(df):
    s=sales_only(df); returns=df.loc[df["IsReturn"] & ~df["IsCancellation"]]
    return {"gross_sales_revenue":float(s["Revenue"].sum()),"sales_orders":int(s["Invoice"].nunique()),"sales_units":int(s["Quantity"].sum()),"unique_products":int(s["StockCode"].nunique()),"unique_customers":int(s["Customer ID"].nunique()),"countries":int(s["Country"].nunique()),"return_revenue":float(returns["Revenue"].sum()),"return_rows":int(len(returns)),"cancellation_orders":int(df.loc[df["IsCancellation"],"Invoice"].nunique())}

def run_analysis(input_path, output_dir):
    df, quality=prepare_dataset(input_path); out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    df.to_pickle(out/"clean_transactions.pkl")
    pd.DataFrame([quality]).to_csv(out/"data_quality_summary.csv",index=False)
    pd.DataFrame([describe_business(df)]).to_csv(out/"business_summary.csv",index=False)
    monthly_revenue(df).to_csv(out/"monthly_revenue.csv",index=False)
    top_products(df,20).to_csv(out/"top_products.csv",index=False)
    country_sales(df,20).to_csv(out/"country_sales.csv",index=False)
    customer_summary(df).to_csv(out/"customer_summary.csv",index=False)
    return df, quality

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--input",required=True); p.add_argument("--output",required=True)
    args=p.parse_args(); print(run_analysis(args.input,args.output)[1])
