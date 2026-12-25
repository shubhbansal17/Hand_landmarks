import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands 
hands = mp_hands.Hands(max_num_hands=2)
cam = cv2.VideoCapture(0)

while cam.isOpened():
    success, frame = cam.read()
    if not success:
        break
    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]
    rgb= cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
           
            pts = []

            for p in (hand.landmark):

                x = int(p.x * w)
                y = int(p.y * h)

                pts.append((x, y))
            # step B: bones
            for start, end in mp_hands.HAND_CONNECTIONS:
                cv2.line(frame, pts[start], pts[end], (255,255,0), 2)

            # step C: joints
            for i,point in enumerate(pts):
                cv2.circle(frame, point, 5, (255, 0, 255), -1)
                cv2.putText(frame, str(i), point,
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    cv2.imshow("Skeleton", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
hands.close()
cv2.destroyAllWindows()