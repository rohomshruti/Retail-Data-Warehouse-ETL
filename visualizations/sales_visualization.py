# Import modules to access the project root folder
import sys
from pathlib import Path

# Add the main project folder to Python's search path
sys.path.append(str(Path(__file__).resolve().parent.parent))

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

# Import MySQL database configuration
from config import DB_CONFIG


def visualize_revenue_by_region():

    # Connect to the MySQL database
    connection = mysql.connector.connect(**DB_CONFIG)

    # SQL query to calculate revenue for each region
    query = """
        SELECT
            region,
            SUM(total_sales) AS revenue
        FROM retail_sales
        GROUP BY region
        ORDER BY revenue DESC;
    """

    # Fetch SQL query results into a Pandas DataFrame
    df = pd.read_sql(query, connection)

    # Close the database connection
    connection.close()

    # Create a bar chart
    plt.figure(figsize=(10, 6))

    # Display region-wise revenue
    plt.bar(df["region"], df["revenue"])

    # Add chart title and axis labels
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Revenue")

    # Display revenue values above each bar
    for index, value in enumerate(df["revenue"]):
        plt.text(index, value, f"{value:,.0f}", ha="center")

    # Adjust spacing
    plt.tight_layout()

    # Save the chart as an image
    plt.savefig("visualizations/revenue_by_region.png")

    # Display the chart
    plt.show()




def visualize_revenue_by_category():

    # Connect to the MySQL database
    connection = mysql.connector.connect(**DB_CONFIG)

    # SQL query to calculate revenue by category
    query = """
        SELECT
            category,
            SUM(total_sales) AS revenue
        FROM retail_sales
        GROUP BY category
        ORDER BY revenue DESC;
    """

    # Store query results in a Pandas DataFrame
    df = pd.read_sql(query, connection)

    # Close the database connection
    connection.close()

    # Create a pie chart
    plt.figure(figsize=(8, 8))

    # Display revenue distribution by category
    plt.pie(
        df["revenue"],
        labels=df["category"],
        autopct="%1.1f%%",
        startangle=90
    )

    # Add chart title
    plt.title("Revenue Distribution by Product Category")

    # Save the chart
    plt.savefig("visualizations/revenue_by_category.png")

    # Display the chart
    plt.show()


# Execute the visualization function
if __name__ == "__main__":
    visualize_revenue_by_region()
    visualize_revenue_by_category()
