import socket
import threading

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

def handle_client(server_sock, client_addr):
    connected = True
    while connected:
        length_upcoming = server_sock.recv(data).decode(format)

        if length_upcoming:
            message = server_sock.recv(int(length_upcoming)).decode(format)
            
            if message == "disconnect":
                connected = False
                server_sock.send("Disconnected from Server".encode(format))
            else:
                print(f"Message from Client {client_addr} is: {message}")

                count = 0
                for i in message:
                    if i.lower() in ['a', 'e', 'i', 'o', 'u']:
                        count += 1
                if count == 0:
                    server_sock.send("Not enough vowels".encode(format))
                elif count<=2:
                    server_sock.send("Enough vowels I guess".encode(format))
                else:
                    server_sock.send(f"Too many vowels".encode(format))
                print(f"Vowel count for the message '{message}' is {count}") 
    server_sock.close()

while True:
    server_sock, client_addr = server.accept()

    thread = threading.Thread(target = handle_client, args = (server_sock, client_addr))
    thread.start()