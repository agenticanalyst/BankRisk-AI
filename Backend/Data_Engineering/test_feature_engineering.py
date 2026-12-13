from pyspark.sql import SparkSession

from Data_Engineering.ingestion import load_banking_data
from Data_Engineering.Cleaning import clean_banking_data
from Data_Engineering.feature_engineering import create_financial_features


spark = (
    SparkSession.builder
    .appName("BankingFeatureEngineering")
    .master("local[*]")
    .getOrCreate()
)

try:
    df = load_banking_data(spark)

    cleaned_df = clean_banking_data(df)

    featured_df = create_financial_features(cleaned_df)

finally:
    spark.stop()