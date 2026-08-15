from llm import generate_sql

question = "Which are the top 5 products by revenue?"

sql = generate_sql(question)

print("\nGenerated SQL:")
print(sql)