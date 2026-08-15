import os
from dotenv import load_dotenv
from google import genai


# Load variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY was not found in the .env file."
    )


# Create Gemini client
client = genai.Client(
    api_key=API_KEY,
    http_options={"api_version": "v1"}
)


def generate_sql(user_question):

    schema = """
    Table: sales

    Columns:

    invoice_no:
        Invoice number identifying a transaction.

    product_id:
        Unique product code.

    product_name:
        Name/description of the product.

    quantity:
        Number of units purchased.

    order_date:
        Date and time of the transaction.

    unit_price:
        Price per unit.

    customer_id:
        Customer identifier.

    country:
        Country of the customer.

    revenue:
        Total revenue for the line item.
        Calculated as quantity * unit_price.
    """

    prompt = f"""
You are an expert SQL analyst working with a SQLite retail database.

Your task is to convert a user's natural-language question
into a valid SQLite SQL query.

DATABASE SCHEMA:
{schema}

IMPORTANT RULES:

1. Generate SQLite-compatible SQL.
2. Use ONLY the table and columns provided in the schema.
3. Generate only SELECT queries.
4. Never generate INSERT, UPDATE, DELETE, DROP, ALTER,
   CREATE, or other database-modifying statements.
5. Do not invent columns.
6. Use revenue when the user asks about sales or revenue.
7. Return ONLY the SQL query.
8. Do not use markdown code fences.
9. Do not provide explanations.

USER QUESTION:
{user_question}
"""

    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    return interaction.output_text.strip()