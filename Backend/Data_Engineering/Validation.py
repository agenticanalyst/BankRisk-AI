from pyspark.sql import functions as F


def validate_banking_data(df):

    print("\n========== BANKING DATA VALIDATION ==========")

    # 1. Define validation rules

    checks = [
        ("Invalid Age",
         (F.col("age") >= 18) & (F.col("age") <= 100)),

        ("Invalid Income",
         F.col("income") > 0),

        ("Invalid Credit Score",
         (F.col("credit_score") >= 300) &
         (F.col("credit_score") <= 850)),

        ("Invalid Loan Amount",
         F.col("loan_amount") >= 0),

        ("Invalid Existing Debt",
         F.col("existing_debt") >= 0),

        ("Invalid Employment Years",
         (F.col("employment_years") >= 0) &
         (F.col("employment_years") <= F.col("age"))),

        ("Invalid Previous Default",
         F.col("previous_default").isin(0, 1)),

        ("Invalid Risk Level",
         F.col("risk_level").isin("LOW", "MEDIUM", "HIGH")),

        ("Invalid Debt-to-Income Ratio",
         F.abs(
             F.col("debt_to_income") -
             (F.col("existing_debt") / F.col("income"))
         ) <= 0.01),

        ("Invalid Loan-to-Income Ratio",
         F.abs(
             F.col("loan_to_income") -
             (F.col("loan_amount") / F.col("income"))
         ) <= 0.01)
    ]

    # 2. Check missing values

    missing_check = F.lit(True)

    for column in df.columns:
        missing_check = (
            missing_check & F.col(column).isNotNull()
        )

    checks.append(("Missing Values", missing_check))

    # 3. Generate validation errors

    error_columns = [
        F.when(~condition, F.lit(name))
        for name, condition in checks
    ]

    validated_df = df.withColumn(
        "validation_errors",
        F.concat_ws(", ", *error_columns)
    )

    # 4. Separate valid and invalid records

    valid_df = validated_df.filter(
        F.col("validation_errors") == ""
    ).drop("validation_errors")

    invalid_df = validated_df.filter(
        F.col("validation_errors") != ""
    )

    # 5. Generate validation report

    total_records = df.count()
    valid_records = valid_df.count()
    invalid_records = invalid_df.count()

    success_rate = (
        (valid_records / total_records) * 100
        if total_records > 0 else 0
    )

    print("\n========== VALIDATION REPORT ==========")

    print("Total Records:", total_records)
    print("Valid Records:", valid_records)
    print("Invalid Records:", invalid_records)

    print("Success Rate:", round(success_rate, 2), "%")

    # 6. Display invalid records

    if invalid_records > 0:

        print("\nInvalid Records Details:")

        invalid_df.select(
            "age",
            "income",
            "credit_score",
            "risk_level",
            "validation_errors"
        ).show(truncate=False)

    else:

        print("\nAll records passed validation!")

    return valid_df, invalid_df
