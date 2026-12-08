
import pandas as pd

def transform_data(df):

    print("Starting data transformation...")

    # 1. Remove duplicate records
    df = df.drop_duplicates()

    # 2. Remove records with missing customer IDs
    df = df.dropna(subset=["customer_id"])

    # 3. Remove invalid quantities
    df = df[df["quantity"] > 0]

    # 4. Remove zero or negative prices
    df = df[df["unit_price"] > 0]

    # 5. Standardize text columns
    df["category"] = df["category"].str.strip().str.title()
    df["region"] = df["region"].str.strip().str.title()

    # 6. Convert order_date into datetime
    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    # 7. Remove invalid dates
    df = df.dropna(subset=["order_date"])

    # 8. Create total sales column
    df["total_sales"] = df["quantity"] * df["unit_price"]

    print("\nTransformation completed!")
    print("Remaining records:", len(df))

    return df


if __name__ == "__main__":

    from extract import extract_data

    data = extract_data()
    cleaned_data = transform_data(data)

    print("\nCleaned dataset:")
    print(cleaned_data.head())

    print("\nMissing values:")
    print(cleaned_data.isnull().sum())
