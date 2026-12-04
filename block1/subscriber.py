import redis 
import os
from dotenv import load_dotenv
from redis.client import PubSub
import time

IDLE_TIMEOUT_SECONDS = 5
load_dotenv()

r= redis.Redis(host='localhost', port=6380, db=0,decode_responses=True) # Create a connection to the Redis server

def get_subscriber() -> PubSub:
    pubsub= r.pubsub() # create a pubsub object
    pubsub.subscribe(os.getenv("ORDER_CHANNEL")) # subscribe to the order channel
    return pubsub

def get_messages(pubsub: PubSub):
    while True:
        message = pubsub.get_message(timeout=IDLE_TIMEOUT_SECONDS)
        if message is None:
            print(f"No message received in {IDLE_TIMEOUT_SECONDS} seconds")
            break
        if message['type'] == 'message':
            print(message['data'])
        elif message['type'] == 'subscribe':
            print(f"Subscribed to {message['channel']}")
        elif message['type'] == 'unsubscribe':
            print(f"Unsubscribed from {message['channel']}")
        elif message['type'] == 'psubscribe':
            print(f"Subscribed to {message['pattern']}")
        elif message['type'] == 'punsubscribe':
            print(f"Unsubscribed from {message['pattern']}")

def main():
    pubsub = get_subscriber()
    try:
        get_messages(pubsub)
    except KeyboardInterrupt:
        print("Keyboard interrupt received, exiting...")
        pubsub.close()
        exit(0)
    
    finally:
        pubsub.close()
        print("Subscriber closed")

if __name__ == "__main__": # means main() only runs when you execute the file directly
    main()

