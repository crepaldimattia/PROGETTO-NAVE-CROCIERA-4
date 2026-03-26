import socket  # modulo per la comunicazione TCP/IP tra client e server
import json    # modulo per codificare e decodificare dati JSON
import time    # modulo per gestire il tempo, sleep e timestamp
import random  # modulo per generare valori casuali, simulazione sensori
import os      # modulo per operazioni di sistema come percorsi file

# ==============================
# CARICAMENTO CONFIGURAZIONE
# ==============================

# base_path: stringa, contiene il percorso della cartella dove si trova dc.py
# serve per costruire percorsi assoluti ai file di configurazione senza dipendere da dove viene eseguito lo script
base_path = os.path.dirname(__file__)

# config_path: stringa, percorso completo del file JSON di configurazione "configurazionedc.json"
config_path = os.path.join(base_path, "configurazionedc.json")

# lettura del file di configurazione JSON
# config: dizionario, contiene i parametri letti dal file JSON
# Se il file non esiste, stampa un errore e termina il programma
try:
    with open(config_path) as f:
        config = json.load(f)
except FileNotFoundError:
    print("ERRORE: file configurazionedc.json non trovato")
    exit()

# ==============================
# PARAMETRI PRINCIPALI
# ==============================

# HOST: stringa, IP del server (gateway) dove inviare i dati
HOST = config["IP_SERVER"]

# PORT: intero, porta TCP del server (gateway)
PORT = config["PORTA_SERVER"]

# TEMPO: intero o float, tempo in secondi tra un invio e l'altro dei dati
TEMPO = config["TEMPO_RILEVAZIONE"]

# ==============================
# INVIO DATI
# ==============================

# invio_numero: contatore intero, tiene traccia del numero progressivo di invii dei dati
invio_numero = 1

print("DC avviato correttamente...")

# ciclo infinito per simulare la raccolta e l'invio periodico dei dati
while True:
    try:
        # Simulazione sensore temperatura
        # temperatura: float, valore casuale tra 18 e 22 gradi Celsius
        temperatura = round(random.uniform(18, 22), 2)

        # Simulazione sensore umidità
        # umidita: float, valore casuale tra 60% e 70%
        umidita = round(random.uniform(60, 70), 2)

        # dato: dizionario, contiene tutte le informazioni da inviare al gateway
        # chiavi:
        #   cabina: numero identificativo della cabina
        #   ponte: numero identificativo del ponte
        #   temperaturam: valore simulato della temperatura
        #   umiditam: valore simulato dell'umidità
        #   dataeora: timestamp corrente (secondi da epoch)
        #   invionumero: contatore progressivo dell'invio
        #   identita: stringa identificativa del dispositivo
        dato = {
            "cabina": 1,
            "ponte": 1,
            "temperaturam": temperatura,
            "umiditam": umidita,
            "dataeora": int(time.time()),
            "invionumero": invio_numero,
            "identita": "GIOT-001"
        }

        # stampa sul terminale il dato che sarà inviato
        print("DC INVIA:", dato)

        # connessione TCP al gateway
        # s: socket TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))

        # invio dei dati in formato JSON codificato in bytes
        s.send(json.dumps(dato).encode())

        # chiusura della connessione dopo l'invio
        s.close()

        # incremento contatore invio
        invio_numero += 1

        # pausa tra un invio e l'altro (secondi)
        time.sleep(TEMPO)

    # gestione errore se il server non è raggiungibile
    except ConnectionRefusedError:
        print("ERRORE: Gateway non raggiungibile. Avvia iotgwda.py")
        time.sleep(3)

    # gestione di eventuali altri errori
    except Exception as e:
        print("Errore:", e)
        time.sleep(3)
