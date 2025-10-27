import socket
import time
import requests
import json

def get_crypto_price():
    # Example: Bitcoin price API
    url = "https://api.coindesk.com/v1/bpi/currentprice/BTC.json"
    response = requests.get(url)
    data = response.json()
    price = data['bpi']['USD']['rate_float']
    timestamp = data['time']['updated']
    return f"{timestamp} - Bitcoin Price: ${price}"

# Create socket server
HOST = 'localhost'
PORT = 9999

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen(1)
print(f"Listening on port {PORT}...")

conn, addr = s.accept()
print(f"Connection from {addr}")

while True:
    msg = get_crypto_price()
    print(f"Sending: {msg}")
    conn.sendall((msg + "\n").encode('utf-8'))
    time.sleep(5)
