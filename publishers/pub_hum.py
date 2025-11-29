import time
import random
import os
from dotenv import load_dotenv
import paho.mqtt.client as mqtt

load_dotenv()

BROKER = os.getenv("BROKER")
PORT = int(os.getenv("PORT"))
STUDENT_ID = os.getenv("STUDENT_ID")
TOPIC = os.getenv("TOPIC_HUM")

client = mqtt.Client(client_id=f"hum_pub_{STUDENT_ID}")

def on_connect(client, userdata, flags, rc):
    print(f"[PUB_HUM] Connected with result code {rc}")

client.on_connect = on_connect
client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    hum = round(random.uniform(30.0, 70.0), 1)
    while True:
        inc = random.uniform(-1, 1)
        inc = -1 * inc if hum + inc < 25 else inc
        hum += inc
        hum = round(hum, 2)
        msg = f"Humidity={hum}% | ID={STUDENT_ID}"
        print(f"[PUB_HUM] Publishing: {msg}")
        client.publish(TOPIC, msg)
        time.sleep(2)
except KeyboardInterrupt:
    print("[PUB_HUM] Stopped.")
finally:
    client.loop_stop()
    client.disconnect()
