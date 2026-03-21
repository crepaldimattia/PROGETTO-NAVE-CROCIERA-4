# iotgwda.py - Gateway IoT
# Riceve dati dal DC tramite socket TCP, li cifra e li pubblica via MQTT

import socket                   # Libreria per gestire connessioni TCP/IP
import json                     # Libreria per convertire dizionari Python in JSON
import paho.mqtt.client as mqtt # Libreria MQTT per pubblicare i dati su un broker
from crypto import cifra        # Funzione personalizzata per cifrare i dati
import os                       # Libreria per gestire percorsi dei file

# ==============================
# CARICAMENTO PARAMETRI DAL FILE JSON
# ==============================
# Percorso del file parametri.json
param_path = os.path.join(os.path.dirname(__file__), "parametri.json")

# Config -> dizionario contenente tutti i parametri necessari
with open(param_path) as f:
    config = json.load(f)

# Variabili principali
HOST = config["IP_SERVER"]        # IP del gateway su cui ascolta i DC
PORT = config["PORTA_SERVER"]     # Porta TCP su cui il gateway riceve dati
TOPIC = config["TOPIC"]           # Topic MQTT dove pubblicare i dati
BROKER = config["BROKER"]         # Indirizzo del broker MQTT
PORTA_BROKER = config["PORTA_BROKER"]  # Porta del broker MQTT

# ==============================
# CONFIGURAZIONE DEL CLIENT MQTT
# ==============================
# client -> oggetto MQTT che gestisce la connessione e l'invio dei messaggi
client = mqtt.Client()                      # crea il client MQTT
client.connect(BROKER, PORTA_BROKER, 60)   # connette il client al broker
# 60 -> keepalive, mantiene la connessione attiva ogni 60 secondi

# ==============================
# CONFIGURAZIONE SOCKET SERVER
# ==============================
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # crea un socket TCP
server.bind((HOST, PORT))                                   # lega socket a IP e porta
server.listen(5)                                            # mette il server in ascolto (max 5 connessioni in coda)

print("Gateway IoT in attesa di dati...")  # messaggio di debug

# ==============================
# LOOP PRINCIPALE: ATTESA DATI DAL DC
# ==============================
while True:
    # Accept -> attende la connessione da un DC
    # OUTPUT:
    # conn -> oggetto socket per comunicare con il DC
    # addr -> tupla (IP del DC, porta del DC)
    conn, addr = server.accept()

    # Riceve i dati inviati dal DC
    # conn.recv(1024) -> legge al massimo 1024 byte dalla connessione
    # decode() -> converte i byte in stringa leggibile
    data = conn.recv(1024).decode()  # data -> stringa JSON non cifrata

    # Chiude la connessione TCP appena ricevuti i dati
    conn.close()

    # Stampa i dati ricevuti dal DC (debug)
    print("Ricevuto da DC:", data)

    # ==============================
    # CIFRATURA DEI DATI
    # ==============================
    # cifra() -> funzione importata da crypto.py
    # INPUT: data -> stringa JSON non cifrata
    # OUTPUT: dato_cifrato -> stringa JSON cifrata (in questo caso invertita)
    dato_cifrato = cifra(data)

    # ==============================
    # PUBBLICAZIONE MQTT
    # ==============================
    # client.publish(topic, messaggio)
    # INPUT:
    # topic -> stringa, nome del topic MQTT
    # messaggio -> stringa cifrata JSON
    # OUTPUT: None
    client.publish(TOPIC, dato_cifrato)

    # Stampa messaggio di debug per confermare invio
    print("Gateway IoT in invio dati...")
