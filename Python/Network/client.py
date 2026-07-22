import socket
 
# IPC parameters
HOST = '127.0.0.1' # The server's hostname or IP address
PORT = 65432 # The port used by the server
 
# Create socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
 
# Send 'request'
s.sendall(b'Hello, world')
 
# Wait for 'response'
data = s.recv(1024)
print(f"Received data: {repr(data)}")