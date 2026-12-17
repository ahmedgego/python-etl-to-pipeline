# Sales ETL: raw CSV in, clean CSV out
from pathlib import Path

import pandas as pd

INPUT_PATH = "data/sales_raw.csv"
OUTPUT_PATH = "output/sales_clean.csv"


def extract(path):
    return pd.read_csv(path)


def clean_city(df):
    df = df.copy()
    df["city"] = df["city"].str.strip().str.title().fillna("Unknown")
    return df


def clean_quantity(df):
    # empty, zero and negative quantities are not valid orders
    return df[df["quantity"] > 0]


def transform(df):
    df = df.drop_duplicates()
    df = clean_city(df)
    df = clean_quantity(df)
    return df


def load(df, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def main():
    raw = extract(INPUT_PATH)
    clean = transform(raw)
    load(clean, OUTPUT_PATH)
    print(f"Rows in : {len(raw)}")
    print(f"Rows out: {len(clean)}")


if __name__ == "__main__":
    main()
