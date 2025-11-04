import socket

serverMACAddress = '28:37:2F:60:04:8E'
port = 1

s = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
s.connect((serverMACAddress, port))
print("Connected. Type something...")

while 1:
    text = input()
    if text == "quit":
        break
    s.send(text.encode())
s.close()