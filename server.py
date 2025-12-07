import socket


class Server:
    def __init__(self, port, address):
        self.port = port
        self.address = address

    def create_socket(self):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("Created the socket")

    def bind_socket(self):
        self.socket.bind((self.address, self.port))
        print("Binded the port and address to socket")

    def listen_for_connection(self):
        self.socket.listen(5)
        print(f"Listening at {self.address}:{self.port}")

    def accept_connection(self):
        self.new_sock, self.addr = self.socket.accept()
        
    def send_message(self):
        body = '{"message": "Hello from server"}'
        body_byte = body.encode('utf-8')

        body_len = len(body_byte)

        response = (
            f"HTTP/1.1 200 OK\r\n",
            f"Content-Type: application/json\r\n",
            f"Content-Length: {body_len}\r\n",
            f"\r\n"
            f"{body}"
        )
        response = ''.join(response)

        self.new_sock.send(response.encode('utf-8'))
        self.new_sock.close()


if __name__=='__main__':
    server = Server(34000, socket.gethostbyname(socket.gethostname()))
    server.create_socket()
    server.bind_socket()
    server.listen_for_connection()

    while True:
        server.accept_connection()
        server.send_message()

