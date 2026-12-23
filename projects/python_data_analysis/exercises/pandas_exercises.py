"""Pandas practice using the cleaned transaction export."""
from pathlib import Path
import pandas as pd

def run(path):
    df=pd.read_pickle(path)
    example=df.loc[df["IsSale"]].sort_values("Revenue",ascending=False).head(10)
    grouped=df.loc[df["IsSale"]].groupby("Country",as_index=False).agg(revenue=("Revenue","sum"),orders=("Invoice","nunique"))
    missing=df.isna().sum().sort_values(ascending=False)
    deduped=df.drop_duplicates()
    return {"top_rows":example,"country_summary":grouped.sort_values("revenue",ascending=False).head(10),"missing":missing,"deduplicated_rows":len(deduped)}
if __name__=="__main__": print(run("data/processed/clean_transactions.pkl")["country_summary"])
