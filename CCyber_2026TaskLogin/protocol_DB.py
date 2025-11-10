import json
# from cryptography.fernet import Fernet
import  sqlite3
from protocol import *


conn = sqlite3.connect("MyProject.db")

DB_NAME = "Users.db"
TABLE_USERS = "Users"

REG_LOGIN_CMD = ("REG", "SIGNIN")


def create_response_msg_DB(cmd: str, args:str):
    conn = sqlite3.connect("MyProject.db")
    cursor = conn.cursor()
    args2=json.loads(args[0].replace("'", '"'))
    cursor.execute("""INSERT INTO Register (Email, Password) VALUES (?, ?)""",
                   (args2["login"], args2['password']))
    conn.commit()
    request=args
    return f"{len(request):04d}{request}"
   # rows = cursor.fetchall()
    # write_to_log(f"{rows}")

def generate_key() -> bytes:
    return Fernet.generate_key()


def save_client_data(client_data):
    # Here should be code to save data to DB
    pass



def handle_registration(client_socket) -> str:
    data = client_socket.recv(1024).decode()
    registration_data = json.loads(data)

    login = registration_data.get('login')
    password = registration_data.get('password')

    if is_valid(login, password):
        encryption_key = generate_key().decode()
        client_data = {'login': login, 'encryption_key': encryption_key}
        save_client_data(client_data)

        response = {'success': True, 'encryption_key': encryption_key}
    else:
        response = {'success': False, 'error': 'Invalid credentials'}

    client_socket.send(json.dumps(response).encode())


def is_valid(login, password):
    return len(login) > 0 and len(password) > 0
