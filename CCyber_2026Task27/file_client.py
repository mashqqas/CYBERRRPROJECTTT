import socket
import pickle
import os

HOST = '127.0.0.1'
PORT = 8820


def upload(conn):
    sFileName = pickle.loads(conn.recv(1024))
    conn.send(str(sFileName.rsplit("/", 1)[-1]).encode())  # slicing and keeping only the file name and extension
    ok = conn.recv(1024).decode()
    fUploadFile = open(sFileName, "rb")
    # NNN - check the buffer size - is it enough?
    sRead = fUploadFile.read(1024)
    while sRead:
        conn.send(sRead)
        sRead = fUploadFile.read(1024)
    print("Send completed")
    fUploadFile.close()


comm = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
comm.connect((HOST, PORT))

while True:
    elements = {}
    # Receive the directory and decode it
    item = comm.recv(1024).decode('utf-8')
    # if received info - 'copy' command
    if item == 'copy':
        upload(comm)
    else:
        try:
            for p in os.listdir(item):  # Loops all the items in dir
                ptype = None
                p = os.path.join(item, p).replace('\\', '/')  # Full path
                if os.path.isdir(p):
                    ptype = "directory"
                elif os.path.isfile(p):
                    ptype = "file"
                elements[p] = ptype  # Append the full path and its type to the dictionary
        except WindowsError:  # If access to the folder is denied due to low privileges
            print("Access is denied")
        elements = sorted(elements.items())  # Sort dictionary by keys alphabetically. Returns a list
        comm.send(pickle.dumps(elements))  # Send the list of tuples
