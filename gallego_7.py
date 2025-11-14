import socket

def client():
    host = socket.gethostname()
    port = 12345
    
    client_socket = socket.socket()
    
    try:
        client_socket.connect((host, port))
        print("Connected to server.")
        message = input("Send: ")
        
        while message.lower().strip() != 'exit':
            client_socket.send(message.encode())
            message = input("Send: ")
            
        client_socket.close()

    except ConnectionRefusedError:
        print("Error: Could not connect. Is the server running?")
        
    except socket.error as e:
        print(f"Socket error occurred: {e}")

if __name__ == '__main__':
    client()