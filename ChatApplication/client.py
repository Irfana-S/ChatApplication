import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 9999))

# Ask username
username = input("Enter your username: ")
client.send(username.encode())

print("Connected to server")

while True:
    message = input("You: ")
    client.send(message.encode())

    if message.lower() == "exit":
        break

    reply = client.recv(1024).decode()
    print("Server:", reply)

client.close()
