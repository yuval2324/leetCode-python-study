import socket

# Define the server address and port
# 127.0.0.1 means the server is hosted on YOUR machine (localhost)
SERVER_IP = "127.0.0.1" 
PORT = 5000

# 1. Create the socket object
server_socket = socket.socket()

# 2. Bind the socket to the IP and Port
server_socket.bind((SERVER_IP, PORT))

# 3. Start listening for incoming connections
server_socket.listen(1)
print(f"Server is running on {SERVER_IP}:{PORT} and waiting for a client...")

while True:
    # 4. Accept a new connection
    client_socket, client_address = server_socket.accept()
    
    # As per instructions: Print who connected (IP and Port)
    print(f"New connection from: {client_address}")

    try:
        # 5. Receive the message (the name)
        received_data = client_socket.recv(1024).decode()
        print(f"Received from client: {received_data}")

        # 6. Create the response: "hello " + original message
        response = "hello " + received_data

        # 7. Send the response back to the client
        client_socket.sendall(response.encode())
        print(f"Sent response: {response}")

    except Exception as e:
        print(f"Error handling request: {e}")
    
    finally:
        # 8. Close the connection with this specific client
        client_socket.close()
        print("Connection closed. Waiting for next client...")