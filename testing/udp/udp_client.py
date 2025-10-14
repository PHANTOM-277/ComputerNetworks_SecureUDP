import socket
import time
import argparse

HOST = '127.0.0.1'
PORT_UDP_TEST = 8001
BUFFER_SIZE = 65536
NUM_RUNS_PER_PAYLOAD = 5
MESSAGES_PER_RUN = 50 

messages = [
    "Hi",
    "This is a test message.",
    "A"*512,
    "B"*1024,
    "C"*2048
]

parser = argparse.ArgumentParser()
parser.add_argument('--portCLIENT', '-p', type=int, required=True)
args = parser.parse_args()


def measure_udp_rtt(client_udp_socket, message):
    #Measure rtt for one run of 50 messages
    
    #start time counter
    start = time.time()
    
    #send and receive 50 messages
    for _ in range(MESSAGES_PER_RUN):
        client_udp_socket.sendto(message.encode(), (HOST, PORT_UDP_TEST))
        #wait for the echo
        client_udp_socket.recvfrom(BUFFER_SIZE) 
        
    end = time.time()
    
    #total time
    total_rtt = end - start
    
    return total_rtt


def start():
    rtt_results = []
    client_udp_port = args.portCLIENT

    print(f"[Starting Client at port {client_udp_port}]")
    
    # 1. Setup single persistent UDP socket
    client_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, BUFFER_SIZE)
    client_udp_socket.bind((HOST, client_udp_port))
    
    for message in messages:
        sum_rtt_for_all_runs = 0.0
        payload_size = len(message)
        print(f"payload size : {payload_size}")
        time.sleep(1) #Pause before starting test
        for j in range(NUM_RUNS_PER_PAYLOAD):
            #Measure rtt for 50 messages over the persistent socket
            total_rtt_this_run = measure_udp_rtt(client_udp_socket, message)
            sum_rtt_for_all_runs += total_rtt_this_run
            time.sleep(0.5) # Small pause
        
        #calculate the average rtt per run i.e 50 messages.
        avg_rtt_per_run = sum_rtt_for_all_runs / NUM_RUNS_PER_PAYLOAD
        rtt_results.append(avg_rtt_per_run)

    client_udp_socket.close()
    print(rtt_results)

start()
