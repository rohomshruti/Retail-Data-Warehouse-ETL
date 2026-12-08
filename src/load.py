
import mysql.connector
from config import DB_CONFIG

def load_data(df):

    connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor()

    query = """
    INSERT INTO retail_sales (
        order_id, order_date, customer_id,
        product_id, product_name, category,
        quantity, unit_price, region, total_sales
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    records = []

    for _, row in df.iterrows():
        records.append((
            row["order_id"],
            row["order_date"].date(),
            row["customer_id"],
            row["product_id"],
            row["product_name"],
            row["category"],
            int(row["quantity"]),
            float(row["unit_price"]),
            row["region"],
            float(row["total_sales"])
        ))

    cursor.executemany(query, records)
    connection.commit()

    print("Data loaded successfully!")
    print("Records inserted:", cursor.rowcount)

    cursor.close()
    connection.close()
