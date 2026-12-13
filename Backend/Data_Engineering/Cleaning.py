from pyspark.sql import functions as F


def clean_banking_data(df):

    print("\n========== DATA QUALITY CHECK ==========")

    # 1. Total records
    print("Original Records:", df.count())

    # 2. Missing values
    print("\nMissing Values:")

    missing_values = df.select([
        F.count(
            F.when(F.col(c).isNull(), c)
        ).alias(c)
        for c in df.columns
    ])

    missing_values.show()

    # 3. Duplicate records
    duplicate_count = (
        df.count() - df.dropDuplicates().count()
    )

    print("Duplicate Records:", duplicate_count)

    # 4. Remove duplicates
    df = df.dropDuplicates()

    # 5. Remove invalid financial records
    df = df.filter(
        (F.col("age") > 0) &
        (F.col("income") > 0) &
        (F.col("loan_amount") >= 0) &
        (F.col("existing_debt") >= 0) &
        (F.col("credit_score") > 0) &
        (F.col("employment_years") >= 0)
    )

    # 6. Remove invalid risk labels
    df = df.filter(
        F.col("risk_level").isin(
            "LOW", "MEDIUM", "HIGH"
        )
    )

    # 7. Final dataset
    print("\n========== CLEANING SUMMARY ==========")

    print("Final Records:", df.count())

    print("Final Columns:", len(df.columns))

    print("\nCleaned Dataset:")

    df.show(5)

    return df