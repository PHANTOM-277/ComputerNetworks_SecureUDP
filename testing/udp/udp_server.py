import socket

HOST = '127.0.0.1'
PORT_UDP_TEST = 8001  
BUFFER_SIZE = 65536

def start_udp_server():
    #Starts a simple, single-threaded UDP echo server. 
    
    server_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_udp_socket.bind((HOST, PORT_UDP_TEST))
    print(f"[UDP Benchmark] Server Listening on {HOST}:{PORT_UDP_TEST}")
    
    while True:
        # Receive data
        data, addr = server_udp_socket.recvfrom(BUFFER_SIZE)
        if data:
            # Echo the received data back immediately
            server_udp_socket.sendto(data, addr)

start_udp_server()
