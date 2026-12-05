import redis 
import os,sys
import time
from dotenv import load_dotenv

load_dotenv()
ORDER_CHANNEL= os.getenv("ORDER_CHANNEL")

r= redis.Redis(host="localhost", port=6380,db=0,decode_responses=True)

def publish_messaege(label: str, count: int):
    for i in range(count):
        receivers=r.publish(ORDER_CHANNEL, f"Order No. {i+1}") # returns the number of receivers that received the message
        print(f"Publisher [{label}] published message {i+1} to {receivers} receivers")
        time.sleep(1)

def main():
    label= sys.argv[1] if(len(sys.argv) > 1) else "publisher"
    count= int(sys.argv[2]) if(len(sys.argv) > 2) else 10 # message count to publish
    publish_messaege(label, count)

if __name__ == "__main__":
    main()