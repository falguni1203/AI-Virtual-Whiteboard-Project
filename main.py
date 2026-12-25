
import cv2
import mediapipe as mp
import numpy as np

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.75,
    min_tracking_confidence=0.75
)

camera = cv2.VideoCapture(0)
camera.set(3, 1280)
camera.set(4, 720)

canvas = None
prev_x, prev_y = None, None
smooth_x, smooth_y = None, None

smoothing = 0.35
brush_size = 5
eraser_mode = False

colors = [
    ("GREEN", (0, 255, 0)),
    ("BLUE", (255, 0, 0)),
    ("RED", (0, 0, 255)),
    ("YELLOW", (0, 255, 255))
]

current_color = colors[0][1]

def finger_up(hand, tip, pip):
    return hand.landmark[tip].y < hand.landmark[pip].y

def draw_toolbar(frame):
    cv2.rectangle(frame, (0, 0), (1280, 90), (35, 35, 35), -1)

    for i, (name, color) in enumerate(colors):
        x1 = 10 + i * 110
        cv2.rectangle(frame, (x1, 10), (x1 + 95, 75), color, -1)
        cv2.putText(frame, name, (x1 + 5, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    (0, 0, 0), 2)

    cv2.rectangle(frame, (455, 10), (555, 75), (180, 180, 180), -1)
    cv2.putText(frame, "ERASER", (465, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

    cv2.rectangle(frame, (570, 10), (670, 75), (255, 255, 255), -1)
    cv2.putText(frame, "CLEAR", (580, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

    cv2.rectangle(frame, (685, 10), (785, 75), (100, 200, 100), -1)
    cv2.putText(frame, "SAVE", (710, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

def select_tool(x, y):
    global current_color, eraser_mode, canvas

    if not (10 <= y <= 90):
        return

    if 10 <= x <= 105:
        current_color = colors[0][1]
        eraser_mode = False
    elif 120 <= x <= 215:
        current_color = colors[1][1]
        eraser_mode = False
    elif 230 <= x <= 325:
        current_color = colors[2][1]
        eraser_mode = False
    elif 340 <= x <= 435:
        current_color = colors[3][1]
        eraser_mode = False
    elif 455 <= x <= 555:
        eraser_mode = True
    elif 570 <= x <= 670:
        canvas = np.zeros_like(canvas)
    elif 685 <= x <= 785:
        cv2.imwrite("my_whiteboard.png", canvas)
        print("Drawing saved!")

while True:
    success, frame = camera.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    if canvas is None:
        canvas = np.zeros((h, w, 3), dtype=np.uint8)

    draw_toolbar(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame, hand, mp_hands.HAND_CONNECTIONS
            )

            index_up = finger_up(hand, 8, 6)
            middle_up = finger_up(hand, 12, 10)

            index = hand.landmark[8]
            x = int(index.x * w)
            y = int(index.y * h)

            cv2.circle(frame, (x, y), 8, (255, 255, 255), -1)

            if index_up and middle_up:
                # Select toolbar with two fingers
                select_tool(x, y)
                prev_x, prev_y = None, None
                smooth_x, smooth_y = None, None

            elif index_up and not middle_up and y > 100:
                if smooth_x is None:
                    smooth_x, smooth_y = x, y
                else:
                    smooth_x = int(
                        smoothing * x + (1 - smoothing) * smooth_x
                    )
                    smooth_y = int(
                        smoothing * y + (1 - smoothing) * smooth_y
                    )

                if prev_x is not None:
                    color = (0, 0, 0) if eraser_mode else current_color
                    size = 30 if eraser_mode else brush_size

                    cv2.line(
                        canvas,
                        (prev_x, prev_y),
                        (smooth_x, smooth_y),
                        color,
                        size,
                        cv2.LINE_AA
                    )

                prev_x, prev_y = smooth_x, smooth_y

            else:
                prev_x, prev_y = None, None
                smooth_x, smooth_y = None, None

    else:
        prev_x, prev_y = None, None
        smooth_x, smooth_y = None, None

    output = cv2.add(frame, canvas)

    cv2.imshow("AI Virtual Whiteboard", output)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

camera.release()
hands.close()
cv2.destroyAllWindows()
