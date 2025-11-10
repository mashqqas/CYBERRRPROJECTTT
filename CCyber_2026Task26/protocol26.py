"""EX 2.6 protocol implementation
   Author:
   Date:
"""

from datetime import datetime
import socket
import random
import logging

LENGTH_FIELD_SIZE = 2
PORT = 8820
HEADER_SIZE = 2  # 16-bits

# prepare Log file
log_file_path = 'Log.log'
logging.basicConfig(filename=log_file_path, level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
# Open the log file in write mode, which truncates the file to zero length
with open(log_file_path, 'w'):
    pass  # This block is empty intentionally

'''
# TIME cmd
date_time_info = datetime.now()
logging.info(date_time_info)

# NAME cmd
host_name = socket.gethostname()
logging.info(host_name)

# RAND cmd
random_number = random.randint(1, 1000)
logging.info(random_number)

# EXIT cmd
logging.info("Terminating program")
# sys.exit()

msg = input("pls enter your message\n")
'''


def check_cmd(data):
    """Check if the command is defined in the protocol (e.g RAND, NAME, TIME, EXIT)"""
    if (data == "TIME" or data == "NAME" or data == "RAND" or data == "EXIT"):
        return True
    else:
        return False


def create_request_msg(data):
    """Create a valid protocol message, will be sent by client, with length field"""
    request = ""
    if (data == "TIME" or data == "NAME" or data == "RAND" or data == "EXIT"):
        request = "04" + data

    return request


def create_response_msg(data):
    """Create a valid protocol message, will be sent by server, with length field"""
    response = "05Error"
    if data == "TIME":
        response = str(datetime.now())
    elif data == "NAME":
        response = socket.gethostname()
    elif data == "RAND":
        response = f"{random.randint(1,1000)}"
    elif data == "EXIT":
        response = "Bye"

    return f"{len(response):>2}{response}"


def get_msg(my_socket: socket):
    """Extract message from protocol, without the length field
       If length field does not include a number, returns False, "Error" """

    str_header = my_socket.recv(2).decode()
    write_to_log(f"[Protocol] str_header - {str_header}")
    length = int(str_header)
    write_to_log(f"[Protocol] length - {length}")
    if length > 0:
        buf = my_socket.recv(length).decode()
    else:
        return False, ''

    return True, buf


def write_to_log(msg):
    logging.info(msg)
    print(msg)
