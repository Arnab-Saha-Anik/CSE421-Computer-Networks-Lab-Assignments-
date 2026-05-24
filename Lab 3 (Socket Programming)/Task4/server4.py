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
                server_sock.send("Disconnected from Server".encode(format))
            else:
                try:
                    message = int(message)
                except ValueError:
                    try:
                        message = float(message)
                    except ValueError:
                        server_sock.send("Invalid input. Please enter a non-negative number.".encode(format))
                        continue
                print("Message from Client is: ", message)
                salary = 0
                if 0 <= message <= 40:
                    salary = message * 200
                    server_sock.send(f"The person receives salary of TK {salary}".encode(format))
                elif message > 40:
                    salary = 8000 + ((message - 40) * 300)
                    server_sock.send(f"The person receives salary of TK {salary}".encode(format))
                else:
                    server_sock.send("Invalid input. Please enter a non-negative number.".encode(format))

    server_sock.close()