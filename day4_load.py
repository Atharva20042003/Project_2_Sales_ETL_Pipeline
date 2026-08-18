import pandas as pd
from sqlalchemy import create_engine

# 1. MySQL Connection Configuration
user = "root"
password = "YOUR_PASSWORD"  
host = "localhost"
port = ****
database = "sales_etl"

# Engine तयार करा
engine = create_engine("mysql+pymysql://root:YOUR_PASSWORD@localhost/sales_etl")
)

# 2. तुमची तयार असलेली क्लिअर्ड फाइल रीड करा
file_path = "superstore_processed.csv"
df = pd.read_csv(file_path)

# 3. हा सर्व डेटा MySQL मधील 'cleaned_sales' टेबलमध्ये लोड करा
df.to_sql(name="cleaned_sales", con=engine, if_exists="replace", index=False)

print("🎉 Superstore all Clean Data load intoMySQL!")