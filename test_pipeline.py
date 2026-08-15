from llm import generate_sql
from sql_executor import execute_query


question = "Which are the top 5 products by revenue?"


# Step 1: Generate SQL using Gemini
sql = generate_sql(question)

print("\nGenerated SQL:")
print(sql)


# Step 2: Execute SQL against SQLite
result = execute_query(sql)

print("\nQuery Result:")
print(result)