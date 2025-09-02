import socket

#creating the socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)        

#connecting to the server
sock.connect(("127.0.0.1", 12345))

#sending data to the server
message = "Hello, Server!"  
sock.sendall(message.encode())
