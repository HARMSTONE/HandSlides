import sys
import time
from pathlib import Path

import cv2
import mediapipe as mp
import pyautogui

from PySide6.QtWidgets import QApplication
from overlay import ActionOverlay

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "assets" / "gesture_recognizer.task"

#Connections of landmarks for drawing hand skeleton
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (0, 17), (17, 18), (18, 19), (19, 20),
]


def draw_hand(frame, landmarks):
    height, width = frame.shape[:2]
    points = []

    for landmark in landmarks:
        x = max(0, min(int(landmark.x * width), width - 1))
        y = max(0, min(int(landmark.y * height), height - 1))
        points.append((x, y))

    for start, end in HAND_CONNECTIONS:
        cv2.line(frame, points[start], points[end], (255, 180, 50), 2)

    for point in points:
        cv2.circle(frame, point, 5, (0, 255, 120), -1)


def extract_landmarks(hand):
    points = []

    for landmark in hand:
        points.append((landmark.x, landmark.y, landmark.z))

    return points

#Gesture to actions
GESTURE_ACTIONS = {
    "Open_Palm": "NEXT_SLIDE",
    "Victory": "PREVIOUS_SLIDE",
    "Thumb_Up": "START_PRESENTATION",
    "Thumb_Down": "END_PRESENTATION",
}

#Actions to keybinds
ACTION_KEYS = {
    "NEXT_SLIDE": "right",
    "PREVIOUS_SLIDE": "left",
    "START_PRESENTATION": "f5",
    "END_PRESENTATION": "esc"
}

def execute_action(action, overlay):
    key = ACTION_KEYS.get(action)

    if key:

        #Sends key press and updates overlay
        pyautogui.press(key)
        overlay.show_action(action)
        print(f"Executed: {action}")

def main():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Hand tracking model not found: {MODEL_PATH}")

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    overlay = ActionOverlay()

    options = mp.tasks.vision.GestureRecognizerOptions(
        base_options=mp.tasks.BaseOptions(
            model_asset_path=str(MODEL_PATH)
        ),
        running_mode=mp.tasks.vision.RunningMode.VIDEO,
        num_hands=2
)

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        raise RuntimeError("Could not open webcam.")

    print("SlidePilot started. Press Q or ESC to quit.")

    try:
        with mp.tasks.vision.GestureRecognizer.create_from_options(options) as recognizer:
            last_timestamp = 0

            
            last_action = None
            stable_frames = 0
            gesture_ready = True
            
            while True:
                success, frame = camera.read()

                if not success:
                    print("Could not read webcam frame.")
                    break

                frame = cv2.flip(frame, 1)
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                image = mp.Image(
                    image_format=mp.ImageFormat.SRGB,
                    data=rgb_frame
                )

                #Increases timestamp every frame
                timestamp = time.monotonic_ns() // 1_000_000
                timestamp = max(timestamp, last_timestamp + 1)
                last_timestamp = timestamp
                result = recognizer.recognize_for_video(image, timestamp)

                #Ignore low confidence gestures(under 0.60)
                action = None

                for gestures in result.gestures:
                    if gestures and gestures[0].score > 0.60:
                        gesture = gestures[0]
                        action = GESTURE_ACTIONS.get(gesture.category_name)
                        break
                gesture_text = "No gesture detected"

                if action is None:
                    last_action = None
                    stable_frames = 0
                    gesture_ready = True

                elif action == last_action:
                    stable_frames += 1

                else:
                    last_action = action
                    stable_frames = 1

                if stable_frames >= 15 and gesture_ready:
                    print(f"Executing: {action}")
                    execute_action(action, overlay)
                    gesture_ready = False

                for gestures in result.gestures:
                    if gestures:
                        gesture = gestures[0]
                        if gesture.score > 0.60:
                            gesture_text = f"{gesture.category_name} ({gesture.score:.2f})"
                            break

                extracted_hands = []

                for hand in result.hand_landmarks:
                    draw_hand(frame, hand)
                    extracted_hands.append(extract_landmarks(hand))

                #Displays info line in the camera feed
                cv2.putText(
                    frame,
                    f"Hands detected: {len(extracted_hands)}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2
                )

                #-||-
                cv2.putText(
                    frame,
                    gesture_text,
                    (frame.shape[1] - 220, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 0, 0),
                    1
                )

                #-||-
                cv2.putText(
                    frame,
                    "Press Q to quit",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    1
                )

                cv2.imshow("SlidePilot", frame)
                app.processEvents()
                key = cv2.waitKey(1) & 0xFF

                if key == ord("p"):
                    if not extracted_hands:
                        print("No hand detected.")
                    else:
                        for index, (x, y, z) in enumerate(extracted_hands[0]):
                            print(f"Landmark {index}: X={x:.3f}, Y={y:.3f}, Z={z:.3f}")

                if key in (ord("q"), 27):
                    break
                if key == ord("g"):
                    if not result.gestures:
                        print("No hand detected.")
                    else:
                        for index, gestures in enumerate(result.gestures):
                            if gestures:
                                gesture = gestures[0]

                            print(
                                f"Hand {index + 1}: "
                                f"{gesture.category_name} "
                                f"({gesture.score:.2f})"
                            )

    finally:
        overlay.close()
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
