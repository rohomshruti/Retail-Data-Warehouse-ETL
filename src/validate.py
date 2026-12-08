


# Add the project root folder to Python's module search path
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
import mysql.connector
from config import DB_CONFIG


def validate_data():

    # Connect to the MySQL database
    connection = mysql.connector.connect(**DB_CONFIG)

    # Create a cursor to execute SQL queries
    cursor = connection.cursor()

    # Check the total number of records
    cursor.execute("SELECT COUNT(*) FROM retail_sales")
    total_records = cursor.fetchone()[0]

    # Check for missing values in important columns
    cursor.execute("""
        SELECT COUNT(*)
        FROM retail_sales
        WHERE order_id IS NULL
           OR customer_id IS NULL
           OR product_id IS NULL
    """)
    missing_records = cursor.fetchone()[0]

    # Check for invalid quantity or unit price
    cursor.execute("""
        SELECT COUNT(*)
        FROM retail_sales
        WHERE quantity <= 0 OR unit_price <= 0
    """)
    invalid_records = cursor.fetchone()[0]

    # Display validation results
    print("\n========== DATA VALIDATION ==========")
    print("Total records:", total_records)
    print("Records with missing values:", missing_records)
    print("Records with invalid values:", invalid_records)

    # Display the overall validation status
    if missing_records == 0 and invalid_records == 0:
        print("Data validation successful!")
    else:
        print("Data validation failed!")

    # Close database resources
    cursor.close()
    connection.close()


# Run validation when this file is executed directly
if __name__ == "__main__":
    validate_data()
