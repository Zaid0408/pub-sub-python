import redis 
import os,sys
import time
from dotenv import load_dotenv
# Consumer file to read the stream and print the orders 
load_dotenv()
STREAM_NAME= os.getenv("ORDERS_STREAM")

r= redis.Redis(host="localhost", port=6380,db=0,decode_responses=True)


def read_stream():
    last_id = "0" 
    # (Change to "0" if you want to read all existing messages from the beginning first.)
    # Start from "$" to only read NEW messages arriving after the script starts.
    while True:
        try:
            messages= r.xread(streams={STREAM_NAME: last_id}, block=5000) # block=5000 means wait for 5 seconds for new messages
            if not messages:
                continue

            for stream,message in messages:
                for message_id,data in message:
                    print(f"Stream: {stream}, Message ID: {message_id}, Data: {data}")
                    last_id= message_id

            time.sleep(1)
            continue

        except KeyboardInterrupt:
            print("Keyboard interrupt received, exiting...")
            break
        except Exception as e:
            print(f"Error reading stream: {e}")
            time.sleep(1)


def main():
    read_stream()

if __name__ == "__main__":
    main()