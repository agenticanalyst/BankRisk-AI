import pandas as pd


def create_features(df):

    df = df.copy()

    # Avoid division by zero
    df["income"] = df["income"].replace(0, 1)

    # Debt-to-Income Ratio
    df["debt_to_income"] = (
        df["existing_debt"] / df["income"]
    )

    # Loan-to-Income Ratio
    df["loan_to_income"] = (
        df["loan_amount"] / df["income"]
    )

    return df