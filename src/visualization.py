"""Publication-ready visualizations for the portfolio."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from .analysis import sales_only, monthly_revenue, top_products, country_sales

def make_charts(df, out_dir):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True); sns.set_theme(style="whitegrid", context="notebook")
    s=sales_only(df); m=monthly_revenue(df)
    fig,ax=plt.subplots(figsize=(12,5)); ax.plot(m["YearMonth"].astype(str),m["Revenue"],marker="o",color="#2166ac"); ax.set(title="Monthly gross sales revenue",xlabel="Month",ylabel="Revenue"); ax.tick_params(axis="x",rotation=60); fig.tight_layout(); fig.savefig(out/"monthly_revenue.png",dpi=160); plt.close(fig)
    tp=top_products(df,10).sort_values("Revenue"); fig,ax=plt.subplots(figsize=(10,6)); ax.barh(tp["Description"].fillna(tp["StockCode"]).str.slice(0,38),tp["Revenue"],color="#4daf4a"); ax.set(title="Top 10 products by gross revenue",xlabel="Revenue"); fig.tight_layout(); fig.savefig(out/"top_products.png",dpi=160); plt.close(fig)
    cs=country_sales(df,12).sort_values("Revenue"); fig,ax=plt.subplots(figsize=(10,6)); ax.barh(cs["Country"],cs["Revenue"],color="#984ea3"); ax.set(title="Top countries by gross revenue",xlabel="Revenue"); fig.tight_layout(); fig.savefig(out/"country_revenue.png",dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,5)); sns.histplot(s["Revenue"].clip(lower=0,upper=s["Revenue"].quantile(.99)),bins=50,kde=True,ax=ax,color="#ff7f00"); ax.set(title="Transaction revenue distribution (capped at 99th percentile)",xlabel="Revenue"); fig.tight_layout(); fig.savefig(out/"revenue_distribution.png",dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5)); sns.boxplot(data=s.assign(Month=s["InvoiceDate"].dt.month),x="Month",y="Revenue",showfliers=False,ax=ax,color="#a6cee3"); ax.set(title="Monthly transaction revenue spread",ylabel="Revenue"); fig.tight_layout(); fig.savefig(out/"revenue_boxplot.png",dpi=160); plt.close(fig)
    corr=s[["Quantity","Price","Revenue"]].corr(); fig,ax=plt.subplots(figsize=(6,5)); sns.heatmap(corr,annot=True,fmt=".2f",cmap="vlag",center=0,ax=ax); ax.set(title="Transaction-level correlation heatmap"); fig.tight_layout(); fig.savefig(out/"correlation_heatmap.png",dpi=160); plt.close(fig)
    return sorted(str(p) for p in out.glob("*.png"))
