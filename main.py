import logging
import os

# Current script directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. logs फोल्डर तयार करणे आणि Logging Configuration
log_dir = os.path.join(BASE_DIR, "..", "logs")
os.makedirs(log_dir, exist_ok=True)
log_file_path = os.path.join(log_dir, "etl.log")

logging.basicConfig(
    filename=log_file_path,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

print("=" * 60)
print("SALES ETL PIPELINE STARTED")
print("=" * 60)
logging.info("ETL Pipeline Started")

# exec साठी ग्लोबल स्कोपमध्ये logging उपलब्ध करून देणे
global_env = {"logging": logging, "__file__": __file__}

try:
    # Step 1: Extract
    print("\nStep 1: Extracting and profiling data...")
    logging.info("Data extraction started")
    exec(open(os.path.join(BASE_DIR, "day1_extract.py"), encoding='utf-8').read(), global_env)
    logging.info("Data extraction completed successfully")

    # Step 2: Clean
    print("\nStep 2: Cleaning and validating data...")
    logging.info("Data cleaning started")
    exec(open(os.path.join(BASE_DIR, "day2_transform.py"), encoding='utf-8').read(), global_env)
    logging.info("Data cleaning completed successfully")

    # Step 3: Transform
    print("\nStep 3: Transforming data...")
    logging.info("Data transformation started")
    exec(open(os.path.join(BASE_DIR, "day3_transform.py"), encoding='utf-8').read(), global_env)
    logging.info("Data transformation completed successfully")

    # Step 4: Load
    print("\nStep 4: Loading data into MySQL...")
    logging.info("Data loading to MySQL started")
    exec(open(os.path.join(BASE_DIR, "day4_load.py"), encoding='utf-8').read(), global_env)
    logging.info("Data loading to MySQL completed successfully")

    print("\n" + "=" * 60)
    print("SALES ETL PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    logging.info("ETL Pipeline Completed Successfully")

except Exception as e:
    print(f"\n❌ Error encountered during pipeline execution: {e}")
    logging.error(f"ETL Pipeline Failed: {str(e)}")