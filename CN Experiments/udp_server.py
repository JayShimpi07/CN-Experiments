import socket

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to host and port
host = socket.gethostname()
port = 12345
server_socket.bind((host, port))
print("UDP Server is ready to receive files...")

# Receive filename
filename, addr = server_socket.recvfrom(1024)
filename = filename.decode()
print(f"Receiving file: {filename} from {addr}")

# Open file to write data
with open("received_" + filename, "wb") as f:
    while True:
        data, addr = server_socket.recvfrom(4096)
        if data == b"END":
            break
        f.write(data)

print(f"File '{filename}' received successfully and saved as 'received_{filename}'")
server_socket.close()
