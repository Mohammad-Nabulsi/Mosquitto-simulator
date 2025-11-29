import time
import random
import os
from dotenv import load_dotenv
import paho.mqtt.client as mqtt

load_dotenv()

BROKER = os.getenv("BROKER")
PORT = int(os.getenv("PORT"))
STUDENT_ID = os.getenv("STUDENT_ID")
TOPIC = os.getenv("TOPIC_TEMP")

client = mqtt.Client(client_id=f"temp_pub_{STUDENT_ID}")

def on_connect(client, userdata, flags, rc):
    print(f"[PUB_TEMP] Connected with result code {rc}")

client.on_connect = on_connect
client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    temp = round(random.uniform(20.0, 30.0), 2)
    while True:
        inc = random.uniform(-0.3, 0.3)
        inc = -1 * inc if temp + inc < 15 else inc
        temp += inc
        temp = round(temp, 2)
        msg = f"Temperature={temp}C | ID={STUDENT_ID}"
        print(f"[PUB_TEMP] Publishing: {msg}")
        client.publish(TOPIC, msg)
        time.sleep(2)
except KeyboardInterrupt:
    print("[PUB_TEMP] Stopped.")
finally:
    client.loop_stop()
    client.disconnect()
