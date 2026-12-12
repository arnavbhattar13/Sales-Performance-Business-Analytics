from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent
df = pd.read_csv(ROOT / "data" / "sales.csv", parse_dates=["order_date"])
df["revenue"] = df["quantity"] * df["unit_price"]
df["cost"] = df["quantity"] * df["unit_cost"]
df["profit"] = df["revenue"] - df["cost"]
df["month"] = df["order_date"].dt.to_period("M").astype(str)

print("\nSALES SUMMARY")
print(f"Orders: {len(df)}")
print(f"Revenue: Rs. {df.revenue.sum():,.0f}")
print(f"Profit: Rs. {df.profit.sum():,.0f}")
print(f"Profit margin: {df.profit.sum()/df.revenue.sum():.1%}")

print("\nREVENUE BY REGION")
print(df.groupby("region").revenue.sum().sort_values(ascending=False))
print("\nTOP PRODUCTS BY REVENUE")
print(df.groupby("product").revenue.sum().sort_values(ascending=False))
print("\nMONTHLY REVENUE")
print(df.groupby("month").revenue.sum())

df.to_csv(ROOT / "data" / "sales_with_metrics.csv", index=False)
print("\nCreated data/sales_with_metrics.csv")
