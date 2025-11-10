import socket
import pickle
import tkinter
from tkinter import ttk
import os

HOST = '127.0.0.1'
PORT = 8820
WIDTH = 500
HEIGHT = 400


def center(win):
    # Centers the window on the screen
    win.update_idletasks()
    x = (win.winfo_screenwidth() // 2) - (WIDTH // 2)
    y = (win.winfo_screenheight() // 2) - (HEIGHT // 2)
    win.geometry('{}x{}+{}+{}'.format(WIDTH, HEIGHT, x, y))


def autoscroll(sbar, first, last):
    # Hide and show scrollbar as needed
    first, last = float(first), float(last)
    if first <= 0 and last >= 1:
        sbar.grid_remove()
    else:
        sbar.grid()
    sbar.set(first, last)


def populate_roots(tree, conn):
    root_folder = 'E:/'  # The root of the tree
    node = tree.insert('', 'end', text=root_folder,
                       values=[root_folder, "directory"])  # Creates the root node of the tree
    populate_tree(tree, node, conn)


def populate_tree(tree, node, conn):
    if tree.set(node, "type") != 'directory':
        return

    # Delete sub-tree
    tree.delete(*tree.get_children(node))
    # Returns the full path of the node
    curr_path = tree.set(node, 'fullpath').encode("utf-8")
    # Send to the client current path
    conn.send(curr_path)
    # Get from the client dictionary of the sub-folder names
    elements = pickle.loads(conn.recv(5000000))

    # Loop over all sub-items, obtained from the client
    for p in elements:
        # The item name to be displayed
        item_name = os.path.split(p[0])[1]
        # Creates new node
        item_type = tree.insert(node, 'end', text=item_name, values=[p[0], p[1]])
        if p[1] == 'directory':  # This is required just for the plus icon to be displayed near folders
            tree.insert(item_type, 0, text="dummy")
            tree.item(item_type, text=item_name)
        else:
            pass


def update_tree(event):
    tree = event.widget
    populate_tree(tree, tree.focus(), conn)


def double_click(event):
    type = tree.set(tree.focus(), 'type')
    file = None
    # if focus is on the file, not on folder
    if type != 'directory':
        # 'copy' file request will be sent to the client
        conn.send('copy'.encode())
        file = tree.set(tree.focus(), 'fullpath')
        conn.send(pickle.dumps(file))
        sFileName = conn.recv(1024)
        conn.send("ok".encode())
        sData = conn.recv(1024)
        fDownloadFile = open(sFileName, "wb")
        conn.settimeout(5)
        while sData:
            fDownloadFile.write(sData)
            try:
                sData = conn.recv(1024)
            except:
                break
        fDownloadFile.close()
        conn.settimeout(None)
    else:
        pass


# ------------------------------- MAIN ------------------------------ #

comm = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
comm.bind((HOST, PORT))
comm.listen(1)
(conn, addr) = comm.accept()

root = tkinter.Tk()
root.title('Double click on a file to download it (to the current folder)')

vsb = ttk.Scrollbar(orient="vertical")
tree = ttk.Treeview(columns=("fullpath", "type"), displaycolumns='', yscrollcommand=lambda f, l: autoscroll(vsb, f, l))
vsb['command'] = tree.yview

tree.heading("#0", text="Directory Structure", anchor='w')

populate_roots(tree, conn)  # Start with C:/ folder
tree.bind('<<TreeviewOpen>>', update_tree)  # <<TreeviewOpen>> - virtual event, generated before tree opening
tree.bind('<Double-Button-1>', double_click)
tree.grid(column=0, row=0, sticky='nswe')
vsb.grid(column=1, row=0, sticky='ns')
center(root)  # Center the window
root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(0, weight=1)
root.mainloop()
