# BWT Socket Project 🔄

This project implements a **TCP Client-Server** architecture in Python for string processing. The system allows sending a word to a local server, which applies the **Burrows-Wheeler Transform (BWT)** and returns the encoded result.

The project includes a colored command-line interface (CLI) to improve the readability of status messages and errors.

## 📂 File Structure

* **`server.py`**: Handles incoming connections. It listens on port `5000`, receives strings, invokes the BWT function, and returns the transformed string.
* **`client.py`**: Connects to the server, requests input from the user, sends the message, and displays the received response.
* **`bwt.py`**: Module containing the mathematical logic of the *Burrows-Wheeler Transform* algorithm.

## ⚙️ Prerequisites

* **Python 3.x** installed on the system.
* A terminal supporting ANSI escape codes (Linux, macOS, PowerShell, or modern terminals on Windows) to correctly display colors.

## 🚀 How to Run the Project

To execute the project, you need to open two separate terminals: one for the server and one for the client.

### 1. Starting the Server
Open the first terminal and run the server. It will remain waiting for connections.

```bash
python server.py
```
### 2. Starting the Client
Open a second terminal and run the client.
```bash
python client.py
```
### 3. Usage
Once the client is started, the connection will be established.

Enter the word you wish to encode when requested by the prompt:

```bash
Word to encode: BANANA
```
## 🧠 BWT Algorithm Details
The algorithm implemented in the bwt.py file performs the following operations:

1. Converts the input string to uppercase.

2. Adds special markers: ^ (start) and $ (end).

3. Generates all cyclic rotations of the string.

4. Sorts the rotation matrix lexicographically.

5. Returns the last column of the matrix.

Input/Output Example:
- Input: banana

- Processed: ^BANANA$

- BWT Output: ANNB^AA$

## 🔧 Configuration
If you wish to change the IP address or port, you can modify the following variables at the beginning of the server.py and client.py files:
```bash
HOST = "127.0.0.1"
PORT = 5000
```
## 🛡️ Error Handling
The code manages the connection lifecycle using context managers (with statement), ensuring that sockets are closed correctly even in the case of unexpected errors or manual interruption.
