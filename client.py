#Import the socket module as sck
import socket as sck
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
HOST = "127.0.0.1"
PORT = 5000

#Creation of the socket, AF_INET defines the family of the addresses SOCK_STREAM defines the use of TCP protocol
with sck.socket(sck.AF_INET, sck.SOCK_STREAM) as s:

    #Connects to the server using its Address and Port
    s.connect((HOST, PORT))
    print(f"{colors.OKGREEN}{colors.BOLD}Connesso al server {HOST}: {PORT}{colors.ENDC}")
    
    #receive an input from the keyboard and encode it in a byte type variable
    msg = input(f"{colors.BOLD}{colors.WARNING}Parola de codificare:{colors.ENDC}"). encode ()

    #Send the encoded message to the server
    s.sendall(msg)
    print(f"{colors.OKCYAN}Messaggio inviato al server.{colors.ENDC}")

    #Wait for a answer from the server
    echo = s.recv(1024)

    #Decodes the informations received from the server and prints it in the client's terminal
    print(f"{colors.OKBLUE}Parola Codificata in BWT:{colors.ENDC}", echo.decode())

    #When finished the with block automatically close che connection
print(f"{colors.BOLD}{colors.FAIL}Connessione col server interrotta{colors.ENDC}")





