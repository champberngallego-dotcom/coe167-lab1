import socket

def server():
    host = socket.gethostname()
    port = 12345
    
    # SOCK_DGRAM indicates UDP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    server_socket.bind((host, port))
    print("UDP Server is up and listening")
    
    while True:
        # UDP uses recvfrom which returns data AND the address
        data, address = server_socket.recvfrom(1024)
        decoded_data = data.decode()
        
        if not decoded_data:
            break
            
        print(f"Received from {address}: {decoded_data}")
        
    # Note: UDP servers don't strictly "close" a connection 
    # like TCP, but we close the socket when done.
    server_socket.close()
    
if __name__ == '__main__':
    server()