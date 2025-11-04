import socket

HOST = "192.168.0.101"
PORT = 49001
sock = socket.socket()
sock.bind((HOST, PORT))
while 1:
    sock.listen(1)
    conn, addr = sock.accept()
    
    print(addr)
    while 1:
        data = conn.recv(1024)
        if not data:
            break
        print(int.from_bytes(data, "big"))
        conn.send(data.upper())
    conn.close()