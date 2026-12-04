import redis

def check_connection():
    try:
        r=redis.Redis(host='localhost', port=6380, db=0)
        print("Connected to Redis")
    except Exception as e:
        print(f"Error connecting to Redis: {e}")

check_connection()