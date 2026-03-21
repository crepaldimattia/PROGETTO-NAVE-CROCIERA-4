import paho.mqtt.client as mqtt
import json
import sys
import os

# FIX IMPORT crypto.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from crypto import decifra

DBFILE = "db.json"
TOPIC = "iotnavi/+/misure"
BROKER = "broker.hivemq.com"
PORTA = 1883

def on_connect(client, userdata, flags, rc):
    print("Connesso al broker")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    dato_cifrato = msg.payload.decode()
    dato_decifrato = decifra(dato_cifrato)

    print("Ricevuto (decifrato):", dato_decifrato)

    with open(DBFILE, "a") as f:
        f.write(dato_decifrato + "\n")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORTA, 60)
client.loop_forever()
