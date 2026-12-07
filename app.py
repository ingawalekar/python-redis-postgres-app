from fastapi import FastAPI
import redis
import psycopg2

app = FastAPI()

@app.get("/")
def root():

    try:
        r = redis.Redis(host="redis", port=6379)
        redis_status = r.ping()
    except Exception as e:
        redis_status = str(e)

    try:
        conn = psycopg2.connect(
            host="postgres",
            database="devopslab",
            user="admin",
            password="Pass@123"
        )
        conn.close()
        postgres_status = "connected"
    except Exception as e:
        postgres_status = str(e)

    return {
        "application": "python-db-app",
        "redis": str(redis_status),
        "postgres": postgres_status
    }
