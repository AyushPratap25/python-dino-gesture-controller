import cv2 as cv
import mediapipe as mp
import time
import pyautogui
import threading


# MediaPipe API references: classes and enums
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
RunningMode = mp.tasks.vision.RunningMode


# Store the latest detected gesture 
latest_gesture = None

# One shared lock to synchronize access to latest_gesture
gesture_lock = threading.Lock()


# Function is called whenever the prediction result is ready by the model
def on_result(result, output_image, timestamp_ms):
    global latest_gesture

    gesture = None

    # Extract the first detected gesture, if available
    if result.gestures:
        gesture = result.gestures[0][0].category_name

    # Update the latest gesture safely 
    with gesture_lock:
        latest_gesture = gesture


# Configure Gesture Recognizer for live webcam input 
options = GestureRecognizerOptions(
    base_options=BaseOptions(
        model_asset_path="models/gesture_recognizer.task"
    ),
    running_mode=RunningMode.LIVE_STREAM,
    num_hands=1,
    result_callback=on_result
)


# Initialize webcam (use 0 for the default webcam)
CAMERA_ID = 0

JUMP_INTERVAL = 0.583 # 583 milliseconds
last_jump_time = None  

cap = cv.VideoCapture(CAMERA_ID)

# Create the Gesture Recognizer using the configured options 
with GestureRecognizer.create_from_options(options) as recognizer:

    # Continue capturing the frame while webcam is open
    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        # Convert BGR (OpenCV) to RGB (MediaPipe)
        rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

        # Create MediaPipe image object
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Generate a timestamp for the current frame    
        timestamp_ms = time.monotonic_ns() // 1_000_000

        # Send the frame for the gesture recognition
        recognizer.recognize_async(mp_image, timestamp_ms)

        # Read the latest prediction from the callback 
        with gesture_lock:
            gesture = latest_gesture

        # T-Rex game gesture logic

        # Press SPACE when closed fist is detected 
        if gesture == "Closed_Fist":

            current_time = time.monotonic()

            if (last_jump_time is None or current_time - last_jump_time >= JUMP_INTERVAL):
                pyautogui.press("space")
                print(pyautogui.getActiveWindowTitle())
                last_jump_time = current_time

        else:
            last_jump_time = None 
                    
        # Display gesture over the frame
        cv.putText(frame,str(gesture), (20, 40), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255,0), 2)

        # Display the frame    
        cv.imshow("T-rex Gesture Control", frame)

        # Press Q to exit the program 
        if cv.waitKey(1) & 0xFF == ord("q"):
            break


# Release resources
cap.release()
cv.destroyAllWindows()
