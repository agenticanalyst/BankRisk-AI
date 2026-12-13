from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

# Backend directory
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite database path
DATABASE_PATH = BASE_DIR / "data" / "credit_risk.db"

# SQLite connection
DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(DATABASE_URL)


def load_customer_data():

    query = text("SELECT * FROM credit_risk_dataset")

    with engine.connect() as connection:
        df = pd.read_sql_query(query, connection)

    return df


if __name__ == "__main__":

    df = load_customer_data()

    print("DATA LOADED SUCCESSFULLY")
    print("Dataset Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nRisk Distribution:")
    print(df["risk_level"].value_counts())

    print("\nFirst 5 Records:")
    print(df.head())