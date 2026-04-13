print("Hello from Databricks!")

x = 10
y = 20
print("x + y =", x + y)

data = [
    (1, "Alice", 85),
    (2, "Bob", 90),
    (3, "Charlie", 78)
]

columns = ["id", "name", "score"]

df = spark.createDataFrame(data, columns)
df.show()

df_filtered = df.filter(df.score >= 80)
display(df_filtered)

df.createOrReplaceTempView("students")

result = spark.sql("""
SELECT name, score
FROM students
WHERE score >= 80
ORDER BY score DESC
""")

display(result)