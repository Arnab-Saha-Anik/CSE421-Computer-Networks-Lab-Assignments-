import socket

data = 16
format = 'utf-8'
server_port = 5000
hostname = socket.gethostname()
client_ip = socket.gethostbyname(hostname)
server_ip = client_ip

server_socket_addr = (server_ip, server_port)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(server_socket_addr)

def sending_msg(msg):
    message = msg.encode(format)
    msg_length = len(message)
    msg_length_str = str(msg_length).encode(format)
    msg_length_str += b' ' * (data - len(msg_length_str))
    
    client.send(msg_length_str)
    client.send(message)


sending_msg(f"Client's IP address is {client_ip} and Client's device name is {hostname}")
sending_msg("disconnect")
