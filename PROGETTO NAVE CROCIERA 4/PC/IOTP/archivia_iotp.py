import paho.mqtt.client as mqtt
import json
import sys
import os

# ====== Fix percorso crypto.py ======
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from crypto import decifra

# ====== Percorso sicuro db.json ======
base_path = os.path.dirname(__file__)
DBFILE = os.path.join(base_path, "db.json")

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

    # ====== Salvataggio in JSON array ======
    if os.path.exists(DBFILE):
        with open(DBFILE, "r") as f:
            try:
                dati = json.load(f)
            except json.JSONDecodeError:
                dati = []
    else:
        dati = []

    dati.append(json.loads(dato_decifrato))

    with open(DBFILE, "w") as f:
        json.dump(dati, f, indent=2)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORTA, 60)
client.loop_forever()
