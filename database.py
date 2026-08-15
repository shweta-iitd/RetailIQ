import sqlite3
import pandas as pd
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).resolve().parent
EXCEL_PATH = BASE_DIR / "data" / "Online Retail.xlsx"
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "retail.db"

def create_database():

    print("Reading Excel file...")

    # Read the Excel dataset
    df = pd.read_excel(EXCEL_PATH)

    print(f"Original rows: {len(df)}")

    # Remove rows with missing important information
    df = df.dropna(
        subset=[
            "InvoiceNo",
            "StockCode",
            "Description",
            "Quantity",
            "InvoiceDate",
            "UnitPrice"
        ]
    )

    # Convert InvoiceNo to string
    df["InvoiceNo"] = df["InvoiceNo"].astype(str)

    # Remove cancelled transactions
    # In this dataset, cancelled invoices start with 'C'
    df = df[
        ~df["InvoiceNo"].str.startswith("C")
    ]

    # Remove invalid quantities and prices
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]
    # Remove non-product transactions such as postage and charges
    df = df[df["StockCode"] != "DOT"]

    # Calculate revenue
    df["Revenue"] = (
        df["Quantity"] * df["UnitPrice"]
    )

    # Rename columns to cleaner names
    df = df.rename(
        columns={
            "InvoiceNo": "invoice_no",
            "StockCode": "product_id",
            "Description": "product_name",
            "Quantity": "quantity",
            "InvoiceDate": "order_date",
            "UnitPrice": "unit_price",
            "CustomerID": "customer_id",
            "Country": "country",
            "Revenue": "revenue"
        }
    )

    # Create database directory if it doesn't exist
    DB_DIR.mkdir(exist_ok=True)

    # Connect to SQLite
    conn = sqlite3.connect(DB_PATH)

    # Save dataframe as SQLite table
    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print(f"Cleaned rows: {len(df)}")
    print(f"Database created at: {DB_PATH}")
    print("Table created: sales")


if __name__ == "__main__":
    create_database()