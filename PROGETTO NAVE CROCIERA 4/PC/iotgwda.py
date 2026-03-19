import socket
import json
import paho.mqtt.client as mqtt
from crypto import cifra

# caricamento parametri
with open("parametri.json") as f:
    config = json.load(f)

HOST = config["IP_SERVER"]
PORT = config["PORTA_SERVER"]
TOPIC = config["TOPIC"]
BROKER = config["BROKER"]
PORTA_BROKER = config["PORTA_BROKER"]

# setup MQTT
client = mqtt.Client()
client.connect(BROKER, PORTA_BROKER, 60)

# socket server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)
print("Gateway IoT in attesa di dati...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    conn.close()
    print("Ricevuto da DC:", data)

    # cifratura e pubblicazione MQTT
    dato_cifrato = cifra(data)
    client.publish(TOPIC, dato_cifrato)
    print("Gateway IoT in invio dati...")