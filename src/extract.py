
import pandas as pd

def extract_data():
    file_path = "data/retail_sales.csv"

    df = pd.read_csv(file_path)

    print("Data extracted successfully!")
    print("\nFirst 5 records:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn information:")
    print(df.info())

    return df


if __name__ == "__main__":
    extract_data()
