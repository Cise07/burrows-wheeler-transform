# BWT Socket Project 🔄

Questo progetto implementa un'architettura **Client-Server TCP** in Python per l'elaborazione di stringhe. Il sistema permette di inviare una parola a un server locale, il quale applica la **Trasformata di Burrows-Wheeler (BWT)** e restituisce il risultato codificato.

Il progetto include un'interfaccia a riga di comando (CLI) colorata per migliorare la leggibilità dei messaggi di stato e degli errori.

## 📂 Struttura dei File

* **`server.py`**: Gestisce le connessioni in entrata. Rimane in ascolto sulla porta `5000`, riceve le stringhe, invoca la funzione BWT e restituisce la stringa trasformata.
* **`client.py`**: Si connette al server, richiede l'input all'utente, invia il messaggio e mostra la risposta ricevuta.
* **`bwt.py`**: Modulo contenente la logica matematica dell'algoritmo *Burrows-Wheeler Transform*.

## ⚙️ Prerequisiti

* **Python 3.x** installato sul sistema.
* Un terminale che supporti i codici di escape ANSI (Linux, macOS, PowerShell, o terminali moderni su Windows) per visualizzare correttamente i colori.

## 🚀 Come avviare il progetto

Per eseguire il progetto è necessario aprire due terminali separati: uno per il server e uno per il client.

### 1. Avvio del Server
Apri il primo terminale ed esegui il server. Questo rimarrà in attesa di connessioni.

```bash
python server.py
```

### 2. Avvio del Client
Apri un secondo terminale ed esegui il client.

```bash
python client.py
```

### 3. Utilizzo

 1. Una volta avviato il clientm verrà stabilita la connessione.
 2. Inserisci la parola che desideri codificare quando richiesto dal prompt:

 ```bash
Parola da codificare: BANANA
```

## 🧠 Dettagli sull'Algoritmo BWT

L'algoritmo implementato nel file bwt.py esegue le seguenti operazioni:

1. Converte la stringa in input in maiuscolo.

2. Aggiunge i marcatori speciali: ^ (inizio) e $ (fine).

3. Genera tutte le rotazioni cicliche della stringa.

4. Ordina la matrice delle rotazioni lessicograficamente.

5. Restituisce l'ultima colonna della matrice.

### Esempio di input/output:

- Input: banana

- Processato: ^BANANA$

- Output BWT: ANNB^AA$

## 🔧 Configurazione
Se desideri modificare l'indirizzo IP o la porta, puoi modificare le seguenti variabili all'inizio dei file server.py e client.py:

Python

 ```Python
HOST = "127.0.0.1"
PORT = 5000
```


## 🛡️ Gestione Errori
Il codice gestisce il ciclo di vita della connessione utilizzando i context manager (with statement), garantendo che i socket vengano chiusi correttamente anche in caso di errori imprevisti o interruzione manuale.


