import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))


import cv2
from camera.camera_capture import start_camera
from pose.pose_detector import detect_pose
from gesture.gesture_logic import detect_gesture
from game.game_engine import update_game
cap = start_camera()

while True:

    ret, frame = cap.read()

    frame, results = detect_pose(frame)

    command = detect_gesture(results)

    update_game(command)

    cv2.imshow("Body Game Control", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()