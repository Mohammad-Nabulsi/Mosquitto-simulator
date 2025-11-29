import time
import random
import os
from dotenv import load_dotenv
import paho.mqtt.client as mqtt

load_dotenv()

BROKER = os.getenv("BROKER")
PORT = int(os.getenv("PORT"))
STUDENT_ID = os.getenv("STUDENT_ID")
TOPIC = os.getenv("TOPIC_PEOPLE")

client = mqtt.Client(client_id=f"people_pub_{STUDENT_ID}")

def on_connect(client, userdata, flags, rc):
    print(f"[PUB_PEOPLE] Connected with result code {rc}")

client.on_connect = on_connect
client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    people = random.randint(0, 30)
    while True:
        inc = random.randint(-4, 4)
        inc = -1 * inc if people + inc < 0 else inc
        people += inc
        msg = f"People={people} | ID={STUDENT_ID}"
        print(f"[PUB_PEOPLE] Publishing: {msg}")
        client.publish(TOPIC, msg)
        time.sleep(2)
except KeyboardInterrupt:
    print("[PUB_PEOPLE] Stopped.")
finally:
    client.loop_stop()
    client.disconnect()
