import socket
import json
import time
import random
import os
import json

# caricamento parametri Wi-Fi/DC se esistente
with open("configurazionedc.json") as f:
    config = json.load(f)

HOST = config["IP_SERVER"]
PORT = config["PORTA_SERVER"]

invio_numero = 1

while True:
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

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.send(json.dumps(dato).encode())
    s.close()

    invio_numero += 1
    time.sleep(config["TEMPO_RILEVAZIONE"])