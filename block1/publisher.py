import redis 
import os
import time
from dotenv import load_dotenv

load_dotenv()
ORDER_CHANNEL= os.getenv("ORDER_CHANNEL")

r= redis.Redis(host="localhost", port=6380,db=0,decode_responses=True)

def publish_messaege():
    for i in range(10):
        r.publish(ORDER_CHANNEL, f"Order No. {i+1}")
        print(f"Published message {i+1}")
        time.sleep(1)

def main():
    publish_messaege()

if __name__ == "__main__":
    main()