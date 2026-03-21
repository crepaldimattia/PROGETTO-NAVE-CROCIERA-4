import socket                 # Per creare il server TCP che riceve dati dai DC
import json                   # Per convertire dict <-> stringa JSON
import paho.mqtt.client as mqtt  # Per pubblicare i dati sul broker MQTT
from crypto import cifra      # Funzione personalizzata per cifrare dati
import os                     # Per gestire percorsi in modo sicuro

# ====== Caricamento parametri da file JSON ======
# Legge il file parametri.json nella stessa cartella dello script
param_path = os.path.join(os.path.dirname(__file__), "parametri.json")
with open(param_path) as f:
    config = json.load(f)  # Carica un dizionario con le configurazioni

# ====== Variabili di configurazione ======
HOST = config["IP_SERVER"]          # IP su cui il server socket ascolta
PORT = config["PORTA_SERVER"]       # Porta TCP su cui il server socket ascolta
TOPIC = config["TOPIC"]             # Topic MQTT su cui pubblicare i dati
BROKER = config["BROKER"]           # Indirizzo del broker MQTT
PORTA_BROKER = config["PORTA_BROKER"]  # Porta del broker MQTT

# ====== Configurazione client MQTT ======
client = mqtt.Client()              # Crea il client MQTT
client.connect(BROKER, PORTA_BROKER, 60)  # Connette il client al broker

# ====== Configurazione server socket ======
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Crea un server TCP
server.bind((HOST, PORT))                                   # Associa IP e porta
server.listen(5)                                            # In ascolto con max 5 connessioni in coda

print("Gateway IoT in attesa di dati...")  # Messaggio di stato

# ===============================
# CICLO PRINCIPALE: RICEZIONE DATI
# ===============================
# Il ciclo accetta connessioni dai DC, riceve i dati, li cifra e li invia via MQTT
while True:
    conn, addr = server.accept()          # Accetta una nuova connessione TCP
    data = conn.recv(1024).decode()       # Riceve fino a 1024 byte e decodifica in stringa
    conn.close()                          # Chiude subito la connessione
    print("Ricevuto da DC:", data)       # Stampa il dato ricevuto

    # ====== CIFRATURA DATI ======
    # La funzione cifra() prende in input la stringa data e restituisce una stringa cifrata
    dato_cifrato = cifra(data)

    # ====== PUBBLICAZIONE SU MQTT ======
    # client.publish(topic, message) invia il messaggio cifrato al broker MQTT
    client.publish(TOPIC, dato_cifrato)
    print("Gateway IoT in invio dati...")
