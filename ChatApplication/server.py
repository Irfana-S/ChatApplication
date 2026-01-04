import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9999))
server.listen(1)

print("Server started. Waiting for connection...")

conn, addr = server.accept()
print("Connected with", addr)

# Receive username
username = conn.recv(1024).decode()
print(f"{username} joined the chat")

while True:
    message = conn.recv(1024).decode()
    if message.lower() == "exit":
        print(f"{username} left the chat.")
        break

    print(f"{username}: {message}")

    reply = input("You: ")
    conn.send(reply.encode())

conn.close()
server.close()
