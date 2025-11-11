import socket

# Create a TCP/IP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Get the local machine name (or use your IP)
host = socket.gethostname()
port = 12345

# Bind the socket to the port
server_socket.bind((host, port))

# Listen for incoming connections
server_socket.listen(1)
print("Server is listening on port", port)

# Wait for a connection
conn, addr = server_socket.accept()
print("Connected to:", addr)

# a. Say Hello to Each Other
client_msg = conn.recv(1024).decode()
print("Client says:", client_msg)

conn.send("Hello Client! Connection Established.".encode())

# b. File Transfer
filename = conn.recv(1024).decode()
print(f"Receiving file: {filename}")

with open("received_" + filename, "wb") as f:
    while True:
        data = conn.recv(1024)
        if not data:
            break
        f.write(data)

print("File received successfully.")
conn.close()
