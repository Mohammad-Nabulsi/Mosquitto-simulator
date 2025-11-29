# MQTT Lab – Mosquitto + Paho

## Overview
This lab demonstrates a working MQTT setup using the Mosquitto broker and Python Paho MQTT clients. Three publishers send sensor data (temperature, humidity, people count), and three subscribers listen to their specific topics.

## Topics
- `sensors/room1/temperature`
- `sensors/room1/humidity`
- `sensors/room1/people`

## Tools Used
- Mosquitto MQTT Broker  
- Python Paho MQTT Client  
- Windows CMD

## Publishers
- `temp_pub.py`
- `hum_pub.py`
- `people_pub.py`

Each publisher sends messages in the format:
<value> | <StudentID>

## Subscribers
- `temp_sub.py`
- `hum_sub.py`
- `people_sub.py`

Each subscriber logs received messages.

## Logs
CSV logs and screenshots of Mosquitto message flow are included in the `logs/` directory.

## Running the System
Start the broker:
mosquitto -v

Run the root app.py.

## Student Info
**Name:** Mohammad Nabulsi  
**Student ID:** <12217457>
