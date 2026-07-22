import socket
 
# IPC parameters
HOST = '127.0.0.1' # Standard loopback interface address (localhost)
PORT = 65432 # Port to listen on (non-privileged ports are > 1023)
 
# Create socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen(0)
 
# Start listening loop
while True:
    # Accept 'request'
    conn, addr = s.accept()
    print('Connected by', addr)
    # Process 'request'
    while True:
        data = conn.recv(1024)
        if not data:
            break
        # Send 'response'
        conn.sendall(data)