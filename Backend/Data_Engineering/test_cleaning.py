from pyspark.sql import SparkSession

from Data_Engineering.ingestion import load_banking_data
from Data_Engineering.Cleaning import clean_banking_data


spark = (
    SparkSession.builder
    .appName("BankingDataCleaning")
    .master("local[*]")
    .getOrCreate()
)

df = load_banking_data(spark)

cleaned_df = clean_banking_data(df)

spark.stop()