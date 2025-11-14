import socket

def server():
    host = socket.gethostname()
    port = 12345
    
    server_socket = socket.socket()
    
    try:
        server_socket.bind((host, port))
        
        server_socket.listen(2)
        print("Server is waiting for connections...")
        
        conn, address = server_socket.accept()
        print("Connection successful from: " + str(address))

        while True:
            data = conn.recv(1024).decode()
            if not data:
                break
            print("Received: " + str(data))
            
        conn.close()

    except OSError as e:
        print(f"Error: The port {port} is already being used. {e}")
        
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
        
    finally:
        server_socket.close()

if __name__ == '__main__':
    server()