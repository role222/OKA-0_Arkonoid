import cv2
import numpy as np
from time import sleep
import socket

serverMACAddress = '08:A6:F7:17:CF:42'
port = 1
s = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
s.connect((serverMACAddress, port))

ball_x = 0
ball_y = 0

robot_x = 0
robot_y = 0

robot_id = 34

ono = 75
line_thickness = 2

cam_cap_read = 1

coef_cor_image = 0.5
sp_min = 100
sp_coef = 2

f = open(r'C:\Users\User\Desktop\progect\OKA-0_Arconoid\arconoid_new\color_calibrate\variable.txt', 'r')

ball_var = f.readline()
ball_h1 = int(ball_var[0:int(ball_var.find(" "))])
ball_var = ball_var[int(ball_var.find(" ")+1):]
ball_s1 = int(ball_var[0:int(ball_var.find(" "))])
ball_var = ball_var[int(ball_var.find(" ")+1):]
ball_v1 = int(ball_var[0:int(ball_var.find(" "))])
ball_var = ball_var[int(ball_var.find(" ")+1):]
ball_h2 = int(ball_var[0:int(ball_var.find(" "))])
ball_var = ball_var[int(ball_var.find(" ")+1):]
ball_s2 = int(ball_var[0:int(ball_var.find(" "))])
ball_var = ball_var[int(ball_var.find(" ")+1):]
ball_v2 = int(ball_var[0:])

ball_min = np.array((ball_h1, ball_s1, ball_v1), np.uint8)
ball_max = np.array((ball_h2, ball_s2, ball_v2), np.uint8)

f.close()

cap = cv2.VideoCapture(cam_cap_read)

while True:
            if cv2.waitKey(1) & 0xFF == 27:
                break
            success, image = cap.read()

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV )

            lines = np.copy(image)
            robot = np.copy(image)
            ball = cv2.inRange(hsv, ball_min, ball_max)

            w1 = image.shape[0]
            h1 = image.shape[1]

            ball_m = cv2.moments(ball, 1)
            ball_01 = ball_m['m01']
            ball_10 = ball_m['m10']
            ball_Area = ball_m['m00']
            if ball_Area > 100:
                ball_x = int(ball_10 / ball_Area)
                ball_y = int(ball_01 / ball_Area)
                cv2.circle(lines, (int(ball_x), int(ball_y)), 10, (255,255,0), -1)
                cv2.line(lines, (int(ball_x + ono), 0), (int(ball_x + ono), int(w1)), (255, 255, 0), thickness=line_thickness)
                cv2.line(lines, (int(ball_x - ono), 0), (int(ball_x - ono), int(w1)), (255, 255, 0), thickness=line_thickness)

            aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
            parameters = cv2.aruco.DetectorParameters()
            detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)
            corners, ids, rejected = detector.detectMarkers(gray)
            cv2.aruco.drawDetectedMarkers(robot, corners, ids)
            if ids == robot_id:
                robot_x = (corners[0][0][0][0] + corners[0][0][2][0]) / 2
                robot_y = (corners[0][0][0][1] + corners[0][0][2][1]) / 2
                robot_x = int(robot_x)
                robot_y = int(robot_y)
                cv2.circle(lines, (robot_x, robot_y), 5, (0, 0, 255), -1)

            err = int(float((ball_x)-(robot_x)) * sp_coef)
            if(err >= 255):
                 err = 255
            elif(err <= -255):
                 err = -255
            if(abs(err) > ono):
                if(err >= 0):
                    s.send(str(str(err) + ";").encode())
                    sleep(0.1)
                    s.send(str(str(0) + ";").encode())
                    sleep(0.3)
                elif(err < 0):
                    s.send(str(str((-err) + 1000) + ";").encode())
                    sleep(0.1)
                    s.send(str(str(0) + ";").encode())
                    sleep(0.3)

            if(abs(robot_y/10 - ball_y/10) < 4 and abs(err) < ono):
                s.send(str("2000" + ";").encode())
                sleep(0.5)

            cv2.namedWindow('finale', cv2.WINDOW_NORMAL) 
            cv2.namedWindow('ball',   cv2.WINDOW_NORMAL) 
            cv2.namedWindow('robot',  cv2.WINDOW_NORMAL) 
            cv2.namedWindow('cap',    cv2.WINDOW_NORMAL) 

            cv2.resizeWindow('finale', int(h1 * coef_cor_image), int(w1 * coef_cor_image))
            cv2.resizeWindow('ball',   int(h1 * coef_cor_image), int(w1 * coef_cor_image))
            cv2.resizeWindow('robot',  int(h1 * coef_cor_image), int(w1 * coef_cor_image))
            cv2.resizeWindow('cap',    int(h1 * coef_cor_image), int(w1 * coef_cor_image))

            cv2.imshow('finale', lines)
            cv2.imshow('ball', ball)
            cv2.imshow('robot', robot)
            cv2.imshow('cap', image)
s.close()