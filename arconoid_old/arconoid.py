import cv2
import numpy as np

import serial

ser = serial.Serial(
    port='COM30',
    baudrate=9600,
    parity=serial.PARITY_ODD,
    stopbits=serial.STOPBITS_TWO,
    bytesize=serial.SEVENBITS
)

#import video
k = 0.5
gfx = 0
gfy = 0
rfx = 0
rfy = 0

ono = 25
line_thickness = 2

red_min = np.array((169, 100, 100), np.uint8)
red_max = np.array((189, 255, 255), np.uint8)

grn_min = np.array((53, 0, 0), np.uint8)
grn_max = np.array((83, 255, 255), np.uint8)

cap = cv2.VideoCapture(0)

def rmx(f):
    # Creating buffer
    if not hasattr(rmx, "buffer"):
        rmx.buffer = [f] * 3

    # Move buffer to actually values ( [0, 1, 2] -> [1, 2, 3] )
    rmx.buffer = rmx.buffer[1:]
    rmx.buffer.append(f)

    # Calculation median
    a = rmx.buffer[0]
    b = rmx.buffer[1]
    c = rmx.buffer[2]
    middle = max(a, c) if (max(a, b) == max(b, c)) else max(b, min(a, c))

    return middle
def rmy(f):
    # Creating buffer
    if not hasattr(rmy, "buffer"):
        rmy.buffer = [f] * 3

    # Move buffer to actually values ( [0, 1, 2] -> [1, 2, 3] )
    rmy.buffer = rmy.buffer[1:]
    rmy.buffer.append(f)

    # Calculation median
    a = rmy.buffer[0]
    b = rmy.buffer[1]
    c = rmy.buffer[2]
    middle = max(a, c) if (max(a, b) == max(b, c)) else max(b, min(a, c))

    return middle

def gmx(f):
    # Creating buffer
    if not hasattr(gmx, "buffer"):
        gmx.buffer = [f] * 3

    # Move buffer to actually values ( [0, 1, 2] -> [1, 2, 3] )
    gmx.buffer = gmx.buffer[1:]
    gmx.buffer.append(f)

    # Calculation median
    a = gmx.buffer[0]
    b = gmx.buffer[1]
    c = gmx.buffer[2]
    middle = max(a, c) if (max(a, b) == max(b, c)) else max(b, min(a, c))

    return middle
def gmy(f):
    # Creating buffer
    if not hasattr(gmy, "buffer"):
        gmy.buffer = [f] * 3

    # Move buffer to actually values ( [0, 1, 2] -> [1, 2, 3] )
    gmy.buffer = gmy.buffer[1:]
    gmy.buffer.append(f)

    # Calculation median
    a = gmy.buffer[0]
    b = gmy.buffer[1]
    c = gmy.buffer[2]
    middle = max(a, c) if (max(a, b) == max(b, c)) else max(b, min(a, c))

    return middle

while True:
    if cv2.waitKey(1) & 0xFF == 27:
        break
    success, image = cap.read()
    image = cv2.flip(image, 1)
    for_human = image
    w1 = image.shape[0]
    h1 = image.shape[1]

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV )

    red = cv2.inRange(hsv, red_min, red_max)
    r_m = cv2.moments(red, 1)
    r01 = r_m['m01']
    r10 = r_m['m10']
    rArea = r_m['m00']
    if rArea > 100:
        rx = int(r10 / rArea)
        ry = int(r01 / rArea)
        rfx = rfx + ((rx - rfx) * k)
        rfy = rfy + ((ry - rfy) * k)
        rfx = rmx(rfx)
        rfy = rmy(rfy)
        cv2.circle(for_human, (int(rfx), int(rfy)), 10, (255,255,0), -1)
        cv2.line(for_human, (int(rfx + ono), 0), (int(rfx + ono), int(w1)), (255, 255, 0), thickness=line_thickness)
        cv2.line(for_human, (int(rfx - ono), 0), (int(rfx - ono), int(w1)), (255, 255, 0), thickness=line_thickness)

    grn = cv2.inRange(hsv, grn_min, grn_max)
    g_m = cv2.moments(grn, 1)
    g01 = g_m['m01']
    g10 = g_m['m10']
    gArea = g_m['m00']
    if gArea > 100:
        gx = int(g10 / gArea)
        gy = int(g01 / gArea)
        gfx = gfx + ((gx - gfx) * k)
        gfy = gfy + ((gy - gfy) * k)
        gfx = gmx(gfx)
        gfy = gmy(gfy)
        cv2.circle(for_human, (int(gfx), int(gfy)), 10, (255,0,255), -1)

    #if abs(gfx - rfx) > ono:
    #    if gfx > rfx:
    #        ser.write(('1\r\n').encode())
    #    elif gfx < rfx:
    #        ser.write(('-1\r\n').encode())
    #elif abs(gfx - rfx) < ono:
    #    ser.write(('0\r\n').encode())
    ser.write((str(int(gfx - rfx)) + '\r\n').encode())
    cv2.imshow('lol2', for_human)