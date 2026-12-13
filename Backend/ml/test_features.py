from data_loader import load_customer_data
from preprocessing import create_features


df = load_customer_data()

df = create_features(df)

print(
    df[
        [
            "name",
            "income",
            "existing_debt",
            "loan_amount",
            "debt_to_income",
            "loan_to_income"
        ]
    ]
)