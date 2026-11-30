"""Customer Churn Analysis — Zohan Rind"""
import pandas as pd
df = pd.read_csv("customers.csv")
print("Total customers:", len(df))
print("Churn rate:", df["churned"].mean())
print("\nChurn by plan:")
print(df.groupby("plan")["churned"].mean())
print("\nChurn by tenure:")
print(df.groupby("tenure_group")["churned"].mean())
print("\nChurn by region:")
print(df.groupby("region")["churned"].mean())
