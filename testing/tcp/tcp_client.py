import time
import socket
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--portClient','-p',type=int,required=True)
args = parser.parse_args()


HOST = "127.0.0.1"#loopback
SERVER_PORT = 8000
CLIENT_PORT = args.portClient

messages = [
    "Hi",
    "This is a test message.",
    "A"*512,
    "B"*1024,
    "C"*2048
]

def sendmessages(message, client_port):
    print(f"[Client Initializing at port {client_port} , going to send message :f{message}]")
    start = time.time()
    client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client_socket.bind((HOST,client_port))
    client_socket.connect((HOST,SERVER_PORT))
    for i in range(0,50):
        #send message
        client_socket.sendall(message.encode())
        #wait for echo
        data = client_socket.recv(65536)
        print(f"[Server Echo] {data.decode()}")
    
    end = time.time()
    client_socket.close()
    rtt = end - start
    return rtt

def start():
    offset = 0
    rtt = []
    for i,message in enumerate(messages):
        sum = 0
        for j in range(0,5):
            sum += sendmessages(message, CLIENT_PORT+offset)
            offset += 1
        rtt.append(sum/5)

    print(rtt)

start()
