from pyspark.sql import functions as F


def create_financial_features(df):

    print("\n========== FEATURE ENGINEERING ==========")

    # 1. Debt-to-Income Ratio
    df = df.withColumn(
        "debt_to_income",
        F.col("existing_debt") / F.col("income")
    )

    # 2. Loan-to-Income Ratio
    df = df.withColumn(
        "loan_to_income",
        F.col("loan_amount") / F.col("income")
    )

    # 3. Total Financial Obligation
    df = df.withColumn(
        "total_financial_obligation",
        F.col("existing_debt") + F.col("loan_amount")
    )

    # 4. Credit Score Category
    df = df.withColumn(
        "credit_score_category",
        F.when(F.col("credit_score") >= 750, "EXCELLENT")
        .when(F.col("credit_score") >= 700, "GOOD")
        .when(F.col("credit_score") >= 650, "FAIR")
        .otherwise("POOR")
    )

    # 5. Employment Stability
    df = df.withColumn(
        "employment_stability",
        F.when(F.col("employment_years") >= 10, "HIGH")
        .when(F.col("employment_years") >= 5, "MEDIUM")
        .otherwise("LOW")
    )

    # 6. Previous Default Indicator
    df = df.withColumn(
        "default_history",
        F.when(F.col("previous_default") == 1, "DEFAULTED")
        .otherwise("NO_DEFAULT")
    )

    # 7. Financial Risk Indicator
    df = df.withColumn(
        "financial_risk_indicator",
        F.when(
            (F.col("debt_to_income") > 0.5) |
            (F.col("loan_to_income") > 5),
            "HIGH"
        )
        .when(
            (F.col("debt_to_income") > 0.3) |
            (F.col("loan_to_income") > 3),
            "MEDIUM"
        )
        .otherwise("LOW")
    )

    print("Feature Engineering Completed!")

    print("Total Records:", df.count())
    print("Total Features:", len(df.columns))

    print("\nNew Features:")

    df.select(
        "debt_to_income",
        "loan_to_income",
        "total_financial_obligation",
        "credit_score_category",
        "employment_stability",
        "default_history",
        "financial_risk_indicator"
    ).show(10, truncate=False)

    return df