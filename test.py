import mediapipe as mp
import cv2

cap = cv2.VideoCapture(0)
pose = mp.solutions.pose.Pose()
draw = mp.solutions.drawing_utils

while True:
    ret, frame = cap.read()
    if not ret:
        print("No camera feed")
        break
    rgb = cv2.cvtColor(cv2.flip(frame,1), cv2.COLOR_BGR2RGB)
    res = pose.process(rgb)
    if res.pose_landmarks:
        draw.draw_landmarks(frame, res.pose_landmarks,
                            mp.solutions.pose.POSE_CONNECTIONS)
        print("Skeleton working!")
    cv2.imshow("Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()