
# Retail Data Warehouse and ETL Pipeline

## Project Overview

This project implements a Retail Data Warehouse and ETL Pipeline using Python, Pandas, MySQL, and SQL.

It extracts retail sales data from a CSV file, cleans and transforms the data, and loads the processed records into a MySQL database for business analysis.

The project also includes SQL queries for sales analysis and Matplotlib visualizations to understand sales performance.

## Technologies Used

- Python
- Pandas
- NumPy
- MySQL
- MySQL Connector
- SQL
- Matplotlib

## Project Architecture

The project follows the ETL process:

1. Extract: Read raw retail sales data from a CSV file using Pandas.
2. Transform: Remove duplicate records, handle missing values, validate data, standardize text, and calculate total sales.
3. Load: Store the cleaned data in a MySQL database.

## Dataset

- Total raw records: 150
- Cleaned records: 145
- Number of columns: 9
- Source: Custom-generated sample retail dataset.

The dataset contains order details, customer information, product details, quantity, price, and region.

## Data Cleaning

The following operations are performed:

- Duplicate record removal
- Missing value handling
- Invalid quantity removal
- Invalid price removal
- Date validation
- Category and region standardization
- Total sales calculation

Formula:

Total Sales = Quantity × Unit Price

## SQL Analysis

SQL queries are used to analyse:

- Total revenue
- Revenue by region
- Revenue by product category
- Top-selling products
- Top customers by spending
- Monthly revenue trends
- Invalid sales records

## Data Visualizations

Three visualizations are created using Matplotlib:

1. Revenue by Region
2. Revenue by Product Category
3. Monthly Sales Trend

Charts are saved in the visualizations folder.

## Project Structure

Retail-Data-Warehouse-ETL/
- data/
- src/
- sql/
- visualizations/
- logs/
- main.py
- config.py
- generate_data.py
- requirements.txt
- README.md

## Installation

Install the required Python packages:

pip install -r requirements.txt

## Database Configuration

1. Create a MySQL database named retail_data_warehouse.
2. Create the retail_sales table using sql/create_tables.sql.
3. Update the MySQL credentials in config.py.

## How to Run

Execute the ETL pipeline:

py main.py

Run data validation:

py src/validate.py

Run visualizations:

py visualizations/sales_visualization.py

## Project Outcome

Successfully developed an end-to-end ETL pipeline that processes retail sales data, stores cleaned records in MySQL, performs SQL-based business analysis, and generates visual insights using Matplotlib.
