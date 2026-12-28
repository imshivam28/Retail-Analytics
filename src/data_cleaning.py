
import pandas as pd
import os



def load_data(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found: {file_path}. "
            "Download the original CSV and place it inside the data folder."
        )

    df = pd.read_csv(file_path)

    print("\nDataset Loaded Successfully!")
    return df



def explore_data(df):

    print("\n========== FIRST FIVE RECORDS ==========")
    print(df.head())

    print("\n========== DATASET INFORMATION ==========")
    df.info()

    print("\n========== STATISTICAL SUMMARY ==========")
    print(df.describe())

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATE RECORDS ==========")
    print(df.duplicated().sum())



def clean_data(df):

    df = df.copy()

    df = df.drop_duplicates()

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    numeric_columns = [
        "quantity",
        "unit_price",
        "marketing_cost"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    required_columns = [
        "order_id",
        "customer_id",
        "product",
        "category",
        "order_date",
        "country"
    ]

    df = df.dropna(subset=required_columns)

    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    df["marketing_cost"] = df["marketing_cost"].fillna(
        df["marketing_cost"].median()
    )

    df["quantity"] = df["quantity"].astype(int)

    df["total_revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    
    df = df.sort_values(
        by="order_date"
    ).reset_index(drop=True)

    print("\nData Cleaning Completed!")

    return df



def save_clean_data(df, file_path):

    os.makedirs(
        os.path.dirname(file_path),
        exist_ok=True
    )

    df.to_csv(
        file_path,
        index=False
    )

    print("\nCleaned dataset saved successfully!")
