import socket

#creating the socket 
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#binding the socket to a specific address and port
interface = "127.0.0.1"
port = 12345
sock.bind((interface, port))

#listening for incoming connections
sock.listen()

#accepting a connection
conc , addr = sock.accept()
print(f"Connection from {addr}")

#receiving data from the client
data = conc.recv(1024)
print(f"Received data: {data.decode()}")

#close the connection
conc.close()
sock.close()