import cv2
import numpy
cap = cv2.VideoCapture(1)
our_id = 34
while True:
    image = cap.read()[1]
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
    parameters = cv2.aruco.DetectorParameters()
    detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)
    corners, ids, rejected = detector.detectMarkers(gray)
    cv2.aruco.drawDetectedMarkers(image, corners, ids)
    x = 0
    y = 0
    if ids == our_id:
        x = (corners[0][0][0][0] + corners[0][0][2][0]) / 2
        y = (corners[0][0][0][1] + corners[0][0][2][1]) / 2
        x = int(x)
        y = int(y)
        cv2.circle(image, (x, y), 5, (0, 0, 255), -1)
    cv2.imshow("image", image)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break