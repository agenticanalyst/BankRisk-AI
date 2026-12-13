from pyspark.sql import SparkSession

from Data_Engineering.ingestion import load_banking_data
from Data_Engineering.Cleaning import clean_banking_data
from Data_Engineering.feature_engineering import create_financial_features
from Data_Engineering.spark_Sql import run_spark_sql_analytics


spark = (
    SparkSession.builder
    .appName("BankingSparkSQL")
    .master("local[*]")
    .getOrCreate()
)

try:
    df = load_banking_data(spark)

    cleaned_df = clean_banking_data(df)

    featured_df = create_financial_features(cleaned_df)

    run_spark_sql_analytics(spark, featured_df)

finally:
    spark.stop()