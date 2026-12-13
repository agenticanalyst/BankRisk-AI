from pyspark.sql import SparkSession


def create_spark_session():

    spark = (
        SparkSession.builder
        .appName("BankingCreditRiskAI")
        .master("local[*]")
        .config("spark.driver.memory", "2g")
        .getOrCreate()
    )

    print("Spark Session Created Successfully!")

    return spark


if __name__ == "__main__":

    spark = create_spark_session()

    print("Spark Version:", spark.version)

    spark.stop()