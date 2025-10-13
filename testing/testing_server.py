import socket
import threading

HOST = '127.0.0.1'
PORT_TCP = 5000
PORT_UDP = 5001

connected_clients = []

lock = threading.Lock()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


print("[Initializing] Binding Socket")
server_socket.bind((HOST,PORT_TCP))
server_udp_socket.bind((HOST,PORT_UDP))
server_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)

def use_lock(use_code , addr):
    #use_code : 1 to add addr to the list , 2 to check if addr exists in the list
    # 3 to remove addr from the list
    with lock:
        if(use_code == 1):
            connected_clients.append(addr)
        elif(use_code == 2):
            client_exists = addr in connected_clients
            if client_exists:
                return True
            else:
                return False
        elif(use_code == 3):
            if addr in connected_clients:
                connected_clients.remove(addr)
                return True
            else:
                return False



def udp_server():
    while True:
        data,addr = server_udp_socket.recvfrom(65536)
        client_exists = use_lock(2,addr)
        if(client_exists):
            print(f"Verified client [{addr}] : {data.decode()}")
            server_udp_socket.sendto(data,addr)
        else:
            print(f"Unverified client [{addr}] : {data.decode()}")

def handle_client(conn,addr):
    print(f"Client connected on TCP : {addr}")
    #use_lock(1,addr) # add this client to verified list
    #now send the udp port 
    msg = '5001'
    conn.sendall(msg.encode())
    data = conn.recv(1024)
    if not data:
        print(f"Client {addr} disconnected without telling udp port")
    client_udp_port = int(data.decode())
    print(f"Received {addr}'s UDP port : {client_udp_port}")
    use_lock(1,(addr[0],client_udp_port))
    conn.sendall('ok'.encode())
    print(f"[Handshake Complete] Sent ok message to {addr}")
    while True:
        data = conn.recv(1024)
        if not data:
            break
    print(f"Client {addr} disconnected tcp connection")
    if(use_lock(3,(addr[0],client_udp_port))): #remove client from verified list
        print(f"Client {addr} removed from verified clients list")
    else:
        print(f"Some error occured removing {addr} from verified clients list")
    
def start_server():
    server_socket.listen(5)
    print(f"[Listening] TCP Server Listening on host {HOST} and port {PORT_TCP}..")

    th_udp = threading.Thread(target=udp_server)
    th_udp.start()
    print(f"[Listening] UDP Server Listening for datagrams on {HOST} and {PORT_UDP}")

    while True:
        conn, addr = server_socket.accept()
        th = threading.Thread(target=handle_client, args=(conn,addr), daemon=True)
        th.start()
        print(f"Number of clients connected : {threading.active_count()-2}")

print("[Starting] Starting server")
start_server()