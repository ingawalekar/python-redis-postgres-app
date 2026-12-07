import redis
import psycopg2
import time

print("Connecting to Redis...")

r = redis.Redis(host="redis", port=6379)

r.set("username", "Ganesh")

print("Redis Value:", r.get("username").decode())

print("Connecting to PostgreSQL...")

conn = psycopg2.connect(
    host="postgres",
    database="devopslab",
    user="admin",
    password="Pass@123"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
)
""")

cur.execute("""
INSERT INTO students(name)
VALUES ('Ganesh')
""")

conn.commit()

cur.execute("SELECT * FROM students")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()

print("Application Completed Successfully")
