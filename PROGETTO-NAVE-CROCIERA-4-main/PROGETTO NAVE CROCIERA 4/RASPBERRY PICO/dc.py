import socket
import json
import time
import random
import os

# ==============================
# CARICAMENTO CONFIGURAZIONE
# ==============================

# prende il percorso della cartella dove si trova dc.py
base_path = os.path.dirname(__file__)

# costruisce percorso sicuro al file JSON
config_path = os.path.join(base_path, "configurazionedc.json")

# lettura configurazione
try:
    with open(config_path) as f:
        config = json.load(f)
except FileNotFoundError:
    print("ERRORE: file configurazionedc.json non trovato")
    exit()

# parametri
HOST = config["IP_SERVER"]
PORT = config["PORTA_SERVER"]
TEMPO = config["TEMPO_RILEVAZIONE"]

# ==============================
# INVIO DATI
# ==============================

invio_numero = 1

print("DC avviato correttamente...")

while True:
    try:
        # simulazione sensore
        temperatura = round(random.uniform(18, 22), 2)
        umidita = round(random.uniform(60, 70), 2)

        dato = {
            "cabina": 1,
            "ponte": 1,
            "temperaturam": temperatura,
            "umiditam": umidita,
            "dataeora": int(time.time()),
            "invionumero": invio_numero,
            "identita": "GIOT-001"
        }

        print("DC INVIA:", dato)

        # connessione al gateway
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))

        # invio dati
        s.send(json.dumps(dato).encode())

        s.close()

        invio_numero += 1
        time.sleep(TEMPO)

    except ConnectionRefusedError:
        print("ERRORE: Gateway non raggiungibile. Avvia iotgwda.py")
        time.sleep(3)

    except Exception as e:
        print("Errore:", e)
        time.sleep(3)
