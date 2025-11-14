import socket

def client():
    host = socket.gethostname()
    port = 12345
    
    # SOCK_DGRAM indicates UDP
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    message = input("Send: ")
    
    while message.lower().strip() != 'exit':
        # UDP uses sendto and requires the address tuple every time
        client_socket.sendto(message.encode(), (host, port))
        message = input("Send: ")
        
    client_socket.close()
    
if __name__ == '__main__':
    client()