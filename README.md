# Retail Sales ETL Pipeline & Power BI Dashboard

An end-to-end data analytics project. A Python ETL pipeline extracts retail
sales data from CSV, cleans and transforms it, loads it into MySQL, and a
Power BI dashboard visualizes the results.

## Tech Stack
Python, Pandas, NumPy, SQLAlchemy, MySQL, Power BI

## Dataset
Superstore Sales dataset (Kaggle) with 9,994 order records.

## Pipeline
1. **Extract:** read the raw CSV using Pandas
2. **Transform:**
   - clean column names
   - check for missing values and duplicates
   - fix data types (dates, postal codes)
   - create 3 new columns: profit_margin, order_month, order_year
   - split the data into 3 tables: orders, customers, products
3. **Load:** insert the data into MySQL (re-runnable, tables are truncated first)
4. **Analyze:** SQL queries using JOIN, GROUP BY, and subqueries
5. **Visualize:** Power BI dashboard connected to MySQL

## Dashboard
- 3 KPI cards: Total Sales, Total Profit, Total Orders
- 4 charts: sales by category, monthly sales trend, sales by region,
  profit by sub-category
- 2 slicers: year and region

![Dashboard](screenshots/dashboard.png)
![Data Model](screenshots/model_view.png)

## Project Structure
- `etl.py` : ETL pipeline
- `schema.sql` : MySQL table creation script
- `queries.sql` : analysis queries
- `retail_sales_dashboard.pbix` : Power BI dashboard
- `data/` : raw dataset
- `screenshots/` : dashboard and query screenshots

## How to Run
1. Run `schema.sql` in MySQL
2. Set your MySQL password in `etl.py`
3. Install packages: `pip install pandas numpy sqlalchemy pymysql cryptography`
4. Run: `python etl.py`
5. Run the queries in `queries.sql`
6. Open the `.pbix` file in Power BI Desktop