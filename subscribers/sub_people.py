import os
from dotenv import load_dotenv
import paho.mqtt.client as mqtt
import csv

load_dotenv()

BROKER = os.getenv("BROKER")
PORT = int(os.getenv("PORT"))
TOPIC = os.getenv("TOPIC_PEOPLE")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))     
LOG_DIR = os.path.join(BASE_DIR, "..", "sensors-rooms-room1")
LOG_DIR = os.path.abspath(LOG_DIR)
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "people.csv")

def log_to_file(message):
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([message])


def on_connect(client, userdata, flags, rc):
    print(f"[SUB_PEOPLE] Connected. Subscribing to {TOPIC}")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    data = msg.payload.decode()
    print(f"[SUB_PEOPLE] Received: {data}")
    log_to_file(data)

client = mqtt.Client(client_id="people_sub")
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
