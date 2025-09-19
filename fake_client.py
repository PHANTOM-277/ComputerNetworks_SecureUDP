import socket

HOST = '127.0.0.1'
SERVER_UDP_PORT = 5001

client_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def send_datagram(msg):
    client_udp_socket.sendto(msg.encode(), (HOST, SERVER_UDP_PORT))

print('This client is an unverified client as it does not make a tcp connection')
while True:
    msg = input('Enter message to send to server : ')
    send_datagram(msg)
    user_exit = int(input('Enter 1 to exit , anything else to continue : '))
    if(user_exit == 1):
        break

client_udp_socket.close()

