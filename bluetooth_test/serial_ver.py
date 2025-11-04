import serial
ser = serial.Serial(
    port='COM7',
    baudrate=9600
)
while 1:
    l = str(str(input()) + str(';'))
    ser.write(l.encode())