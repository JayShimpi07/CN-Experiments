import socket

# Create a TCP/IP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
host = socket.gethostname()  # or use server's IP like '192.168.x.x'
port = 12345
client_socket.connect((host, port))

# a. Say Hello to Each Other
client_socket.send("Hello Server!".encode())
server_msg = client_socket.recv(1024).decode()
print("Server says:", server_msg)

# b. File Transfer
filename = input("Enter the filename to send: ")

client_socket.send(filename.encode())

with open(filename, "rb") as f:
    data = f.read(1024)
    while data:
        client_socket.send(data)
        data = f.read(1024)

print("File sent successfully.")
client_socket.close()
