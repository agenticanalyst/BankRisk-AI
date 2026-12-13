from pyspark.sql import functions as F


def run_spark_sql_analytics(spark, df):

    print("\n========== SPARK SQL ANALYTICS ==========")

    # Step 1: Register DataFrame as SQL Temporary View
    df.createOrReplaceTempView("banking_customers")

    print("\n1. Risk Level Distribution")

    risk_distribution = spark.sql("""
        SELECT
            risk_level,
            COUNT(*) AS total_customers
        FROM banking_customers
        GROUP BY risk_level
        ORDER BY total_customers DESC
    """)

    risk_distribution.show()

    # Step 2: Average Income by Risk Level
    print("\n2. Average Income by Risk Level")

    income_analysis = spark.sql("""
        SELECT
            risk_level,
            ROUND(AVG(income), 2) AS average_income
        FROM banking_customers
        GROUP BY risk_level
        ORDER BY average_income DESC
    """)

    income_analysis.show()

    # Step 3: High Risk Customers
    print("\n3. High Risk Customers")

    high_risk = spark.sql("""
        SELECT
            age,
            income,
            credit_score,
            loan_amount,
            existing_debt,
            risk_level
        FROM banking_customers
        WHERE risk_level = 'HIGH'
        ORDER BY credit_score ASC
    """)

    high_risk.show(10)

    # Step 4: Credit Score Analysis
    print("\n4. Credit Score Analysis")

    credit_analysis = spark.sql("""
        SELECT
            risk_level,
            ROUND(AVG(credit_score), 2) AS avg_credit_score,
            MIN(credit_score) AS min_credit_score,
            MAX(credit_score) AS max_credit_score
        FROM banking_customers
        GROUP BY risk_level
    """)

    credit_analysis.show()

    # Step 5: Overall Banking Statistics
    print("\n5. Overall Banking Statistics")

    overall_stats = spark.sql("""
        SELECT
            COUNT(*) AS total_customers,
            ROUND(AVG(income), 2) AS avg_income,
            ROUND(AVG(loan_amount), 2) AS avg_loan_amount,
            ROUND(AVG(existing_debt), 2) AS avg_existing_debt
        FROM banking_customers
    """)

    overall_stats.show()

    print("\nSpark SQL Analytics Completed Successfully!")

    return {
        "risk_distribution": risk_distribution,
        "income_analysis": income_analysis,
        "high_risk": high_risk,
        "credit_analysis": credit_analysis,
        "overall_stats": overall_stats
    }
