import socket
import ssl
import threading

# Server information
server_address = ('localhost', 12345)

def receive_data(ssl_socket):
    try:
        while True:
            data = ssl_socket.recv(1024)
            if not data:
                break
            print("Received:", data.decode('utf-8'))
    except Exception as e:
        print("Receive error:", e)
    finally:
        ssl_socket.close()
        print("Connection closed.")

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Create SSL context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE   # ⚠️ dùng cho lab / self-signed cert

# Establish SSL connection
ssl_socket = context.wrap_socket(
    client_socket,
    server_hostname='localhost'
)

ssl_socket.connect(server_address)

# Start a thread to receive data from the server
receive_thread = threading.Thread(
    target=receive_data,
    args=(ssl_socket,)
)
receive_thread.daemon = True
receive_thread.start()

# Sending data to the server
try:
    while True:
        message = input("Enter message: ")
        ssl_socket.send(message.encode('utf-8'))

except KeyboardInterrupt:
    print("\nClient stopped.")

finally:
    ssl_socket.close()
