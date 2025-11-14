import socket

def server():
    host = socket.gethostname()
    port = 12345
    
    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(2)
    
    print("Waiting for connection...")
    connection, address = server_socket.accept()
    print("Connected to:", address)
    
    while True:
        # 1. Receive message from client
        data = connection.recv(1024).decode()
        
        if not data:
            break
            
        print("Client says: " + str(data))
        
        # 2. Send reply to client 
        reply = input("Server (You): ")
        connection.send(reply.encode())
        
    connection.close()
    
if __name__ == '__main__':
    server()