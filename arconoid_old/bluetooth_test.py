import serial
ser = serial.Serial(
    port='/dev/ttyUSB0',
    baudrate=9600
)
while 1:
    l = str(input())
    ser.write(fr"{l}+\r\n".encode())
    while not ser.readable(): pass
    print(l, ser.read().decode())
    while not ser.writable(): pass