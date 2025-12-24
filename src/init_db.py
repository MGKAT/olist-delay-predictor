import duckdb

con = duckdb.connect("olist.duckdb")

with open("sql/schema.sql", "r") as f:
    schema_sql = f.read()

con.execute(schema_sql)

con.sql("SELECT * FROM orders LIMIT 5").show()