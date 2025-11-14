import socket

def client():
    host = socket.gethostname()
    port = 12345
    
    client_socket = socket.socket()
    client_socket.connect((host, port))
    
    message = input("Client (You): ")
    
    while message.lower().strip() != 'exit':
        # 1. Send message to server
        client_socket.send(message.encode())
        
        # 2. Wait for server response 
        data = client_socket.recv(1024).decode()
        print("Server says: " + data)
        
        message = input("Client (You): ")
        
    client_socket.close()
    
if __name__ == '__main__':
    client()