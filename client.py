import socket
import threading
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--portUDP', '-u', type=int, required=True)
parser.add_argument('--portTCP', '-t', type=int, required=True)
args = parser.parse_args()

HOST = '127.0.0.1'#address of server
PORT = 5000 #tcp port of server
UDP_PORT = args.portUDP
UDP_PORT_STR = f"{UDP_PORT}"
CLIENT_TCP_PORT = args.portTCP
CLIENT_TCP_PORT_STR = f"{CLIENT_TCP_PORT}"

def send_datagram(server_udp_port, msg):
    client_udp_socket.sendto(msg.encode(), (HOST, server_udp_port))

client_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 65536)
client_udp_socket.bind((HOST,UDP_PORT))
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.bind((HOST,CLIENT_TCP_PORT))
client_socket.connect((HOST,PORT))
data = client_socket.recv(1024)
print(f"Server sent Server's UDP Socket port : {data}")
if not data:   # empty bytes → server disconnected
    print("Server closed the connection")
else:
    #use this `port` given by server , send datagrams to it via udp
    server_udp_port = int(data.decode()) # first decode it
    #now send the client udp port to server tcp 
    client_socket.sendall(UDP_PORT_STR.encode())
    print(f"Sent our udp port {UDP_PORT} to server")
    ok_msg = client_socket.recv(1024)
    if(ok_msg.decode() == 'ok'):
        print("[Handshake Successfull]")
        while True:
            msg = input("Enter message to send to server : ")
            th = threading.Thread(target=send_datagram, args=(server_udp_port, msg))
            th.start()
            data,addr = client_udp_socket.recvfrom(1024)
            if not data:
                print('No echo received')
            else:
                if addr[1] == server_udp_port:
                    print(f'Server Echoes : {data.decode()}')
                else:
                    print(f'Received data not from server : {data.decode()}')
            
            user_exit = int(input('Enter 1 to exit, anything else to continue: '))
            if(user_exit == 1):
                break
    else:
        print('Handshake error.')
    client_socket.close()
    client_udp_socket.close()

