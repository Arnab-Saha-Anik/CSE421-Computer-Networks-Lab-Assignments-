import socket

data = 16
format = 'utf-8'
server_port = 5000
hostname = socket.gethostname()
client_ip = socket.gethostbyname(hostname)
server_ip = client_ip

server_socket_addr = (server_ip, server_port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(server_socket_addr)

server.listen()
print("Server has started to listen........")

while True:
    server_sock, client_addr = server.accept()
    connected = True
    while connected:
        length_upcoming = server_sock.recv(data).decode(format)

        if length_upcoming:
            message = server_sock.recv(int(length_upcoming)).decode(format)
            
            if message == "disconnect":
                connected = False
            else:
                print("Message from client is: ", message)

    server_sock.close()