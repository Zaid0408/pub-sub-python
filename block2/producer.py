import redis 
import os,sys
import time
from dotenv import load_dotenv

load_dotenv()
STREAM_NAME= os.getenv("ORDERS_STREAM")

r= redis.Redis(host="localhost", port=6380,db=0,decode_responses=True)

def produce_order(order_id: str, quantity: int):
    for i in range(5):
        order_data={
            "order_id": order_id,
            "quantity": quantity,
            "timestamp": time.time(),
        }
        entry_id= r.xadd(STREAM_NAME, order_data) # returns the id of the new record
        # Key args here is name: STREAM_NAME, body: order_data, maxlen (int, optional): Caps the stream size so old messages get trimmed automatically
        # Return type: str (or bytes if decode_responses=False) - the auto-generated unique message ID, formatted as <timestamp>-<sequence>
        print(entry_id)
        time.sleep(1)

def main():
    order_id= sys.argv[1] if(len(sys.argv)>1) else "12345"
    quantity= int(sys.argv[2]) if(len(sys.argv)>2) else 2
    produce_order(order_id, quantity)

if __name__ == "__main__":
    main()