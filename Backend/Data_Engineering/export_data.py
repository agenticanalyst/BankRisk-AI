from pathlib import Path


from pathlib import Path


def export_banking_data(df):

    BASE_DIR = Path(__file__).resolve().parent.parent

    OUTPUT_DIR = BASE_DIR / "processed_data"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = OUTPUT_DIR / "banking_risk_data.csv"

    # Convert Spark DataFrame to Pandas
    pandas_df = df.toPandas()

    # Export CSV
    pandas_df.to_csv(csv_path, index=False)

    print("\n========== CSV EXPORT ==========")
    print("CSV Export Successful!")
    print("Total Records:", len(pandas_df))
    print("Total Columns:", len(pandas_df.columns))
    print("Saved Location:", csv_path)

    return csv_path