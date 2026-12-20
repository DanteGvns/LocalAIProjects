import socket
from llama_cpp_standalone_client import LlamaStandaloneClient

import signal
signal.signal(signal.SIGINT, signal.SIG_DFL)

PORT = 54783
BUFFER_SIZE = 4096


def main():
    client = LlamaStandaloneClient()
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(("", PORT))
        server_socket.listen(1)

        print("The server is running...")

        try:
            while True:
                connection_socket, address = server_socket.accept()

                with connection_socket:
                    try:
                        prompt = connection_socket.recv(BUFFER_SIZE).decode("utf-8")
                        response = client.chat(
                            client.get_available_models()[0] if client.get_available_models() else "llama3.1:8b",
                            prompt
                        )
                        connection_socket.sendall(response.encode("utf-8"))
                    except Exception as error:
                        print(f"Client error: {error}")
                        connection_socket.sendall(f"Error: {error}".encode("utf-8"))

        except KeyboardInterrupt:
            print("\nServer shutting down...")


if __name__ == "__main__":
    main()
