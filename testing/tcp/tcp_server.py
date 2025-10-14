import threading
import socket
import time

HOST = "127.0.0.1" #loopback
PORT = 8000

def handle_client(conn,addr):
    print(f"[Client Connection] {addr} conencted")
    while True:
        data = conn.recv(65536)
        if not data:
            break
        else:
            print("[Client {addr} Message] : "+data.decode())
            conn.sendall(data)#echo
    print(f"[Client {addr} disconnected]")
    conn.close()

def start_server():
    print("[Starting Server]")
    server_tcp_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server_tcp_socket.bind((HOST,PORT))
    server_tcp_socket.listen(10)
    print(f"[Listening on {HOST} port {PORT}]")
    while True:
        conn, addr = server_tcp_socket.accept()
        th = threading.Thread(target=handle_client, args=(conn,addr), daemon=True)
        th.start()
        print(f"Number of connected clients: {threading.active_count() -1}")

start_server()