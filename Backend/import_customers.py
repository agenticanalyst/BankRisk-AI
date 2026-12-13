import pandas as pd

from app.database import SessionLocal
from app.models import Customer


def import_customers():

    db = SessionLocal()

    try:
        # Check existing records
        existing_count = db.query(Customer).count()

        if existing_count > 0:
            print(f"Database already contains {existing_count} customers.")
            print("Import skipped to prevent duplicate records.")
            return

        # Load synthetic dataset
        df = pd.read_csv("data/credit_risk_dataset.csv")

        print("Dataset Loaded:", len(df))

        customers = []

        for index, row in df.iterrows():

            customer = Customer(
                name=f"Synthetic Customer {index + 1:04d}",
                age=int(row["age"]),
                income=float(row["income"]),
                credit_score=int(row["credit_score"]),
                loan_amount=float(row["loan_amount"]),
                existing_debt=float(row["existing_debt"]),
                employment_years=float(row["employment_years"]),
                previous_default=bool(row["previous_default"]),
                risk_level=str(row["risk_level"])
            )

            customers.append(customer)

        # Insert records
        db.add_all(customers)
        db.commit()

        print("\nIMPORT SUCCESSFUL!")
        print("Customers Imported:", len(customers))

        final_count = db.query(Customer).count()

        print("Total Database Customers:", final_count)

    except Exception as error:

        db.rollback()
        print("Import Failed:", error)

    finally:
        db.close()


if __name__ == "__main__":
    import_customers()