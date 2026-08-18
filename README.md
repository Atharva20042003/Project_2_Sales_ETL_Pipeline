# Sales ETL Pipeline using Python and MySQL


## 📌 Project Overview


This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, Pandas, SQLAlchemy, and MySQL.

The pipeline extracts Superstore sales data from a CSV file, performs data profiling, cleaning, validation, and business transformations, and finally loads the processed data into a MySQL database for SQL-based business analysis.

The entire ETL workflow can be executed through a single automated pipeline with logging support.
## 🎯 Project Objectives


- Extract sales data from a CSV file
- Perform data profiling and quality checks
- Clean missing values and validate the dataset
- Transform data and create business-related features
- Load processed data into MySQL
- Validate data loading using row count comparison
- Perform SQL-based business analysis
- Automate the complete ETL workflow
- Implement logging for pipeline monitoring


---


# 🔄 ETL Pipeline Workflow


```text
Raw CSV Data
     │
     ▼
Extract & Profiling
     │
     ▼
Data Cleaning & Validation
     │
     ▼
Data Transformation
     │
     ▼
Feature Engineering
     │
     ▼
Processed Dataset
     │
     ▼
Load into MySQL
     │
     ▼
SQL Business Analysis
     │
     ▼


Automated ETL Pipeline + Logging
🛠️ Tech Stack
Python
Pandas
SQLAlchemy
PyMySQL
MySQL
MySQL Workbench
VS Code
Git & GitHub


📂 Project Structure
Project_2_Sales_ETL_Pipeline/
│
├── data/
│   ├── raw/
│   │   └── Superstore.csv
│   │
│   ├── cleaned/
│   │   └── superstore_cleaned.csv
│   │
│   └── processed/
│       └── superstore_processed.csv
│
├── python/
│   ├── day1_extract.py
│   ├── day2_clean.py
│   ├── day3_transform.py
│   ├── day4_load.py
│   └── main.py
│
├── sql/
│   └── business_reports.sql
│
├── logs/
│   └── etl.log
│
├── screenshots/
│
└── README.md


📥 Phase 1: Data Extraction & Profiling

The raw Superstore dataset was loaded using Pandas.

Initial data profiling included:

Dataset dimensions
Data types
Missing values
Duplicate records
Dataset Summary
Total Rows: 9,994
Total Columns: 21
Missing Values: 11 values in Postal Code
Duplicate Rows: 0


🧹 Phase 2: Data Cleaning & Validation

The following cleaning steps were performed:

Converted column names to snake_case
Converted order_date and ship_date to datetime format
Converted postal_code to string format
Filled missing postal codes with Unknown
Checked duplicate records
Performed numeric data validation
Performed date validation

The cleaned dataset was saved as:

data/cleaned/superstore_cleaned.csv


🔄 Phase 3: Data Transformation & Feature Engineering

Several business-related columns were created:

order_year
order_month
order_month_name
order_quarter
shipping_days
profit_margin
sales_category
profit_status

These transformations made the dataset more suitable for business analysis.

The processed dataset was saved as:

data/processed/superstore_processed.csv


🗄️ Phase 4: Loading Data into MySQL

The processed dataset was loaded into MySQL using:

SQLAlchemy
PyMySQL
Pandas to_sql()
Database
sales_etl
Table
cleaned_sales
✅ Data Validation

Row count validation was performed to ensure that no records were lost during the loading process.

Source	Row Count
Python DataFrame	9,994
MySQL Table	9,994

The row counts matched successfully.



📊 SQL Business Analysis

SQL queries were created to analyze:

Overall Business Summary
Category Performance
Region Performance
Monthly Sales and Profit
Top 10 Customers
Loss-Making Products
Shipping Performance
Top 3 Products in Each Category

Advanced SQL concepts used include:

GROUP BY
ORDER BY
HAVING
Aggregate Functions
CTEs
Window Functions
ROW_NUMBER() / Ranking

All SQL queries are available in:



sql/business_reports.sql
⚙️ Automation

The complete ETL workflow was automated using main.py.

The pipeline executes the following stages:

1. Data Extraction
2. Data Cleaning
3. Data Transformation
4. Data Loading into MySQL
5. Validation

The complete pipeline can be executed using:

python main.py
📝 Logging

Logging was implemented to monitor the ETL process.

The log file records major pipeline events such as:

ETL pipeline started
Data extraction completed
Data cleaning completed
Data transformation completed
Data loaded into MySQL
ETL pipeline completed successfully

Log file:

logs/etl.log
📈 Key Learnings

Through this project, I gained hands-on experience with:

Building an end-to-end ETL pipeline
Data profiling and validation
Data cleaning using Pandas
Feature engineering
SQLAlchemy database integration
Loading data from Python to MySQL
SQL business analysis
Window functions and CTEs
ETL automation
Logging and pipeline monitoring
🚀 How to Run the Project
1. Clone the repository
git clone <repository-url>
2. Install required libraries
pip install pandas sqlalchemy pymysql
3. Configure MySQL connection

Update the database credentials in the MySQL connection configuration.

4. Create the database
CREATE DATABASE sales_etl;
5. Run the ETL pipeline
python main.py
📸 Project Screenshots

Screenshots demonstrating the ETL pipeline execution, MySQL data loading, SQL analysis, and logging are available in the screenshots/ folder.

👨‍💻 Author

Atharva Adkar

Aspiring Data Analyst | Python | SQL | Power BI | ETL