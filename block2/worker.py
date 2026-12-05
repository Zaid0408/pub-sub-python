import redis 
import os,sys
import time
from dotenv import load_dotenv
load_dotenv()
STREAM_NAME= os.getenv("ORDERS_STREAM")
GROUP_NAME= "order-workers"

r= redis.Redis(host="localhost", port=6380,db=0,decode_responses=True)

def work_loop(name: str):
    while True:
        try:
            messages=r.xreadgroup(groupname=GROUP_NAME, consumername=name, streams={STREAM_NAME: ">"},count=1 ,block=5000)
            if not messages:
                continue
            for stream,message in messages:
                for message_id,data in message:
                    print(f"Worker [{name}] received message: {data}")
                    r.xack(STREAM_NAME,GROUP_NAME, message_id)
                    print(f"Worker [{name}] acknowledged message: {message_id}")
                    time.sleep(1)
                    continue
        except KeyboardInterrupt:
            print("Keyboard interrupt received, exiting...")
            break
        except Exception as e:
            print(f"Error reading stream: {e}")
            time.sleep(1)
            continue
    print(f"Worker [{name}] closed")

def main():
    name = sys.argv[1] if(len(sys.argv)>1) else "worker"
    work_loop(name)

if __name__ == "__main__":
    main()