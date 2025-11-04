import cv2
import numpy as np
from time import sleep
import serial
ser = serial.Serial('COM27', 38400)

ball_x = 0
ball_y = 0
robot_x = 0
robot_y = 0

ono = 25
line_thickness = 2

f = open(r'C:\Users\User\Desktop\arconoid\variable.txt', 'r')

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

robot_var = f.readline()
robot_h1 = int(robot_var[0:int(robot_var.find(" "))])
robot_var = robot_var[int(robot_var.find(" ")+1):]
robot_s1 = int(robot_var[0:int(robot_var.find(" "))])
robot_var = robot_var[int(robot_var.find(" ")+1):]
robot_v1 = int(robot_var[0:int(robot_var.find(" "))])
robot_var = robot_var[int(robot_var.find(" ")+1):]
robot_h2 = int(robot_var[0:int(robot_var.find(" "))])
robot_var = robot_var[int(robot_var.find(" ")+1):]
robot_s2 = int(robot_var[0:int(robot_var.find(" "))])
robot_var = robot_var[int(robot_var.find(" ")+1):]
robot_v2 = int(robot_var[0:])

ball_min = np.array((ball_h1, ball_s1, ball_v1), np.uint8)
ball_max = np.array((ball_h2, ball_s2, ball_v2), np.uint8)

robot_min = np.array((robot_h1, robot_s1, robot_v1), np.uint8)
robot_max = np.array((robot_h2, robot_s2, robot_v2), np.uint8)

f.close()

cap = cv2.VideoCapture(1)

while True:
            if cv2.waitKey(1) & 0xFF == 27:
                break
            success, image = cap.read()
            image = cv2.flip(image, 1)
            for_human = image
            w1 = image.shape[0]
            h1 = image.shape[1]

            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV )

            ball = cv2.inRange(hsv, ball_min, ball_max)
            ball_m = cv2.moments(ball, 1)
            ball_01 = ball_m['m01']
            ball_10 = ball_m['m10']
            ball_Area = ball_m['m00']
            if ball_Area > 100:
                ball_x = int(ball_10 / ball_Area)
                ball_y = int(ball_01 / ball_Area)
                cv2.circle(for_human, (int(ball_x), int(ball_y)), 10, (255,255,0), -1)
                cv2.line(for_human, (int(ball_x + ono), 0), (int(ball_x + ono), int(w1)), (255, 255, 0), thickness=line_thickness)
                cv2.line(for_human, (int(ball_x - ono), 0), (int(ball_x - ono), int(w1)), (255, 255, 0), thickness=line_thickness)

            robot = cv2.inRange(hsv, robot_min, robot_max)
            robot_m = cv2.moments(robot, 1)
            robot_01 = robot_m['m01']
            robot_10 = robot_m['m10']
            robot_Area = robot_m['m00']
            if robot_Area > 100:
                robot_x = int(robot_10 / robot_Area)
                robot_y = int(robot_01 / robot_Area)
                cv2.circle(for_human, (int(robot_x), int(robot_y)), 10, (255,0,255), -1)

            if(abs(robot_y/10 - ball_y/10) < 2):
                ser.write((str(100) + '\n').encode())
                sleep(1)
            if int((ball_x)/10-(robot_x)/10) >= 0 and int((ball_x)/10-(robot_x)/10) < 100:
                ser.write((str(int(25)) + '\n').encode())
            elif int((ball_x)/10-(robot_x)/10) < 0:
                ser.write((str(int(125)) + '\n').encode())
            cv2.imshow('lol1', for_human)
            cv2.imshow('lol2', ball + robot)
