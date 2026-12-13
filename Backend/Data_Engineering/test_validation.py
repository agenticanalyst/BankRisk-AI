from pyspark.sql import SparkSession

from Data_Engineering.ingestion import load_banking_data
from Data_Engineering.Cleaning import clean_banking_data
from Data_Engineering.Validation import validate_banking_data


spark = (
    SparkSession.builder
    .appName("BankingValidation")
    .master("local[*]")
    .getOrCreate()
)

try:
    # Load dataset
    df = load_banking_data(spark)

    # Clean dataset
    cleaned_df = clean_banking_data(df)

    # Validate dataset
    valid_df, invalid_df = validate_banking_data(cleaned_df)

finally:
    spark.stop()