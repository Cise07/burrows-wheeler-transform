#Import the socket module as sck
import socket as sck
from bwt import bwt
#Class to manage colors in the output
class colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


#Config parameters for the server
HOST = "127.0.0.1" #local ip
PORT = 5000 #The ports on which the server listen

#Creation of the socket, AF_INET defines the family of the addresses SOCK_STREAM defines the use of TCP protocol
with sck.socket(sck.AF_INET, sck. SOCK_STREAM) as s:
    #Bind the socket to the specified HOST and PORT
    s.bind((HOST, PORT))

    #Put the socket in listen mode,the parameter of the method defines how many client can be waiting for connection
    s.listen(1)
    print(f"{colors.BOLD}{colors.UNDERLINE}{colors.HEADER}Server in ascolto all'indirizzo: {HOST} e sulla porta: {PORT} ...{colors.ENDC}")

    #Wait till a client connects,stops the execution of the rest of the code till someone connects
    while True:
        conn, addr = s.accept()
        
        #With the block "with" we can assure that the connection will be automatically closed when the client stops sending thing to the server
        with conn:
            print(f"{colors.OKGREEN}Connessione con il client avvenuta , address client: {addr}{colors.ENDC}")
            
            while True:
                #Receive 1024 bytes from the client
                data = conn.recv(1024)
                
                #If data are received
                if data:
                    parola=data.decode()
                    print(f"Dati ricevuti dal client: {parola}")
                    ris=bwt(parola,"^","$")
                    # Mostra il messaggio in formato leggibile
                    conn.sendall(ris.encode())
                    print("Dati rimandati indietro al client.")
               
                else:
                    break
        print(f"{colors.FAIL}Connessione col client {addr} interrotta,in attesa di altre connessioni...{colors.ENDC}")