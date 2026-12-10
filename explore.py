"""الحلقة 1: ست أسئلة تسألها للداتا قبل ما تجمع أي رقم.

شغّله من مجلد المشروع:
    python explore.py
"""
import pandas as pd

df = pd.read_csv("data/sales_raw.csv")
print("rows, columns:", df.shape)

print("\n1) أنواع الأعمدة إيه؟")
print(df.dtypes)

print("\n2) فيه صفوف متكررة؟")
print("duplicated:", df.duplicated().sum())

print("\n3) المدن كام؟")
print("nunique:", df["city"].nunique())
print(df["city"].value_counts(dropna=False))

print("\n4) الكميات منطقية؟")
print(df.isna().sum())
qty = pd.to_numeric(df["quantity"], errors="coerce")
print("quantity <= 0:", (qty <= 0).sum())

print("\n5) ليه السعر text؟")
price = pd.to_numeric(df["unit_price"], errors="coerce")
print(df.loc[price.isna() & df["unit_price"].notna(), "unit_price"].tolist())

print("\n6) التواريخ حقيقية؟")
dates = pd.to_datetime(df["order_date"], errors="coerce", format="%Y-%m-%d")
print(df.loc[dates.isna() & df["order_date"].notna(), "order_date"].tolist())
