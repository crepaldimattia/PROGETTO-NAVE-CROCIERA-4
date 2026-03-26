import paho.mqtt.client as mqtt  # Libreria per MQTT (publisher/subscriber)
import json                      # Per leggere/scrivere dati JSON
import sys                       # Per modificare il path dei moduli
import os                        # Per gestire percorsi file in modo sicuro

# ====== Fix percorso crypto.py ======
# Questo permette a Python di trovare il modulo crypto.py anche se si trova
# in una cartella superiore rispetto a questa (IOTP/archivia_iotp.py)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from crypto import decifra  # Importa la funzione decifra per decodificare i dati cifrati

# ====== Percorso sicuro al file db.json ======
base_path = os.path.dirname(__file__)       # base_path = percorso della cartella corrente
DBFILE = os.path.join(base_path, "db.json") # DBFILE = percorso completo di db.json
# Serve per leggere/scrivere in modo sicuro anche se cambio cartella

# ====== Parametri MQTT ======
TOPIC = "iotnavi/+/misure"  # Topic MQTT a cui ci si iscrive
BROKER = "broker.hivemq.com" # Broker MQTT pubblico
PORTA = 1883                 # Porta del broker

# ============================
# FUNZIONE: on_connect
# ============================
# Descrizione: funzione di callback che viene chiamata automaticamente quando
# il client MQTT si connette al broker
# Input:
# - client: oggetto MQTT client
# - userdata: eventuali dati utente passati a MQTT (qui non usato)
# - flags: informazioni di connessione (qui non usato)
# - rc: codice di ritorno della connessione (0 = ok)
# Output: Nessuno
# Azione:
# - Stampa "Connesso al broker"
# - Si iscrive al topic MQTT specificato (TOPIC)
def on_connect(client, userdata, flags, rc):
    print("Connesso al broker")
    client.subscribe(TOPIC)

# ============================
# FUNZIONE: on_message
# ============================
# funzione di callback chiamata automaticamente quando arriva
# un messaggio su un topic a cui il client è iscritto
# Input:
# - client: oggetto MQTT client
# - userdata: eventuali dati utente passati a MQTT (qui non usato)
# - msg: oggetto MQTT che contiene i dati ricevuti
# Output: Nessuno
# Azione:
# 1. Decodifica il payload del messaggio (dato_cifrato)
# 2. Decifra i dati usando la funzione decifra
# 3. Stampa a video i dati decifrati
# 4. Apre db.json e li salva in formato JSON array
#    - Se il file non esiste, crea un array vuoto
#    - Se il file esiste ma è vuoto/corrotto, crea un array vuoto
#    - Aggiunge il nuovo dato all'array
#    - Riscrive il file db.json con tutti i dati (indentato per leggibilità)
def on_message(client, userdata, msg):
    # Payload del messaggio MQTT (in bytes) → stringa
    dato_cifrato = msg.payload.decode()

    # Decifra il dato usando crypto.decifra
    dato_decifrato = decifra(dato_cifrato)

    # Stampa i dati decifrati (debug)
    print("Ricevuto (decifrato):", dato_decifrato)

    # ====== Salvataggio in JSON array ======
    if os.path.exists(DBFILE):
        with open(DBFILE, "r") as f:
            try:
                # Legge l'array esistente di dati
                dati = json.load(f)
            except json.JSONDecodeError:
                # Se il file è vuoto o danneggiato, inizializza array vuoto
                dati = []
    else:
        # Se il file non esiste ancora, crea array vuoto
        dati = []

    # Converte la stringa decifrata in un oggetto Python (dict) e aggiunge all'array
    dati.append(json.loads(dato_decifrato))

    # Riscrive tutto l'array in db.json, con indentazione per leggibilità
    with open(DBFILE, "w") as f:
        json.dump(dati, f, indent=2)

# ============================
# CONFIGURAZIONE CLIENT MQTT
# ============================
client = mqtt.Client()          # Crea un oggetto client MQTT
client.on_connect = on_connect  # Associa callback on_connect
client.on_message = on_message  # Associa callback on_message

# Connessione al broker
client.connect(BROKER, PORTA, 60)

# Loop infinito per ricevere messaggi MQTT
# (funzione bloccante, gestisce connessioni e callback)
client.loop_forever()
