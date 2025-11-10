"""EX 2.6 client implementation
   Author:
   Date:
"""

import socket
import protocol26

IP = "127.0.0.1"


def main():
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    my_socket.connect((IP, protocol26.PORT))

    while True:
        # Ask "Enter command"
        user_input = input("Enter command\n")
        # Check if user entered a valid command as defined in protocol
        valid_cmd = protocol26.check_cmd(user_input)

        # If the command is valid:
        if valid_cmd:
            # 1. Create request
            msg = protocol26.create_request_msg(user_input)
            # 2. Send it to the server
            my_socket.send(msg.encode())
            # 3. save to log
            protocol26.write_to_log("[Client] send - " + msg)
            # 4. Get server's response
            valid_msg, buffer = protocol26.get_msg(my_socket)
            # 5. Save response to log
            protocol26.write_to_log("[Client] received - " + buffer)
            # 6. If command is EXIT, break from while loop
            if user_input.lower() == 'exit':
                # Close socket
                my_socket.close()
                break
        else:
            print("Not a valid command")

    print("Closing\n")
    # Close socket


if __name__ == "__main__":
    main()
