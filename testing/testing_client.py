import socket
import threading
import argparse
import time

messages = [
    "Hi",
    "This is a test message.",
    "A"*512,
    "B"*1024,
    "C"*2048
]

parser = argparse.ArgumentParser()
parser.add_argument('--portUDP', '-u', type=int, required=True)
parser.add_argument('--portTCP', '-t', type=int, required=True)
args = parser.parse_args()

HOST = '127.0.0.1'#address of server
PORT = 5000 #tcp port of server

def send_datagram(client_udp_socket,server_udp_port, msg):
    client_udp_socket.sendto(msg.encode(), (HOST, server_udp_port))

def start_connection(message,client_u_port, client_t_port):
    start = time.time() # get time just before starting
    UDP_PORT = client_u_port
    UDP_PORT_STR = f"{UDP_PORT}"
    CLIENT_TCP_PORT = client_t_port
    CLIENT_TCP_PORT_STR = f"{CLIENT_TCP_PORT}"
    #define client udp port
    client_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 65536)
    client_udp_socket.bind((HOST,UDP_PORT))

    #define client tcp port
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
            print('Server responds with handshake ok')
            for i in range(0,10):
                send_datagram(client_udp_socket,server_udp_port,message)
                data,addr = client_udp_socket.recvfrom(65536)
                if not data:
                    print('No echo received')
                else:
                    if addr[1] == server_udp_port:
                        print(f'Server Echoes : {data.decode()}')
                    else:
                        print(f'Received data not from server : {data.decode()}')
        else:
            print("handshake error")
        client_socket.close()
        client_udp_socket.close()
    end = time.time()
    rtt = end - start #calculates the round trip time
    return rtt


def start():
    offset = 0
    rtt = []
    client_udp_port = args.portUDP
    client_tcp_port = args.portTCP
    for i,message in enumerate(messages):
        sum = 0
        time.sleep(2)
        for j in range(0,5):
            sum += start_connection(message, client_udp_port+offset, client_tcp_port+offset)
            offset += 1
            time.sleep(3) 
        rtt.append(sum/5)

    print(rtt)

start()