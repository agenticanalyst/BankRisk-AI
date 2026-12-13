from pyspark.sql import SparkSession

from Data_Engineering.ingestion import load_banking_data
from Data_Engineering.Cleaning import clean_banking_data
from Data_Engineering.feature_engineering import create_financial_features
from Data_Engineering.Validation import validate_banking_data
from Data_Engineering.export_data import export_banking_data


spark = (
    SparkSession.builder
    .appName("BankingDataExport")
    .master("local[*]")
    .getOrCreate()
)

try:
    df = load_banking_data(spark)

    cleaned_df = clean_banking_data(df)

    valid_df, invalid_df = validate_banking_data(cleaned_df)

    featured_df = create_financial_features(valid_df)

    export_banking_data(featured_df)

finally:
    spark.stop()