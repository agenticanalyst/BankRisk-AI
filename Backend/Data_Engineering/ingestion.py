from pathlib import Path
from pyspark.sql import SparkSession


def load_banking_data(spark):

    BASE_DIR = Path(__file__).resolve().parent.parent

    DATA_PATH = BASE_DIR / "data" / "credit_risk_dataset.csv"

    df = spark.read.csv(
        str(DATA_PATH),
        header=True,
        inferSchema=True
    )

    print("BANKING DATA LOADED SUCCESSFULLY")

    print("Total Records:", df.count())

    print("Total Columns:", len(df.columns))

    print("Dataset Schema:")

    df.printSchema()

    return df


if __name__ == "__main__":

    spark = (
        SparkSession.builder
        .appName("BankingDataIngestion")
        .master("local[*]")
        .getOrCreate()
    )

    df = load_banking_data(spark)

    df.show(5)

    spark.stop()