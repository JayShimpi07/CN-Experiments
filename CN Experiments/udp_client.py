import socket
import os

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Server details (change IP if needed)
host = socket.gethostname()
port = 12345

# Input filename to send
filename = input("Enter filename to send (with extension): ")

if not os.path.exists(filename):
    print("File not found!")
    client_socket.close()
    exit()

# Send filename first
client_socket.sendto(filename.encode(), (host, port))

# Send file data
with open(filename, "rb") as f:
    data = f.read(4096)
    while data:
        client_socket.sendto(data, (host, port))
        data = f.read(4096)

# Send end signal
client_socket.sendto(b"END", (host, port))
print(f"File '{filename}' sent successfully.")
client_socket.close()
