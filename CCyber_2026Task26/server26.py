"""EX 2.6 server implementation
   Author:
   Date:
"""

import socket
import protocol26

IP = "0.0.0.0"


def main():
    server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server_socket.bind((IP,protocol26.PORT))
    server_socket.listen()
    protocol26.write_to_log("[Server] Server is up and running")
    (client_socket,client_address) = server_socket.accept()
    protocol26.write_to_log("[Server] Client connected")

    while True:
        response = ''
        # 1. Get message from socket and check it
        valid_msg, cmd = protocol26.get_msg(client_socket)
        # 2. Save to log
        protocol26.write_to_log("[Server] received cmd- " + cmd )

        if valid_msg:
            # 3. If valid command - create response
            if protocol26.check_cmd(cmd):
                # 4. Create response
                response = protocol26.create_response_msg(cmd)
            else:
                response = "Wrong command"
        else:
            response = "Wrong protocol"
            # client_socket.recv(1024)  # Attempt to empty the socket from possible garbage

        # 5. Save to log
        protocol26.write_to_log("[Server] send - " + response)

        # 6. Send response to the client
        client_socket.send(response.encode())

        # Handle EXIT command, no need to respond to the client
        if cmd == "EXIT":
            client_socket.close()
            protocol26.write_to_log("[Server] - closing client socket")


if __name__ == "__main__":
    main()
