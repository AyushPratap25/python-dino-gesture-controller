# T-Rex Gesture Controller 🦖

A Python-based hand gesture recognition project that lets you control the Chrome Dino game using hand gestures through your webcam.

The project uses **OpenCV** to capture webcam frames, **MediaPipe Gesture Recognizer** to identify hand gestures, and **PyAutoGUI** to simulate keyboard inputs.

## Project Structure

```text
t-rex-gesture-controller/
│
├── assets/
│   └── mediapipe-hand-landmarks.webp
│
├── models/
│   └── gesture_recognizer.task
│
├── main.py
│
└── README.md
```

## MediaPipe Hand Landmarks

MediaPipe tracks a hand using 21 landmarks placed across the wrist and fingers. The illustration below shows the landmark IDs and their corresponding names.

![MediaPipe hand landmarks](assets/mediapipe-hand-landmarks.webp)

## How It Works

The diagram below shows how webcam frames are sent to MediaPipe and how the returned gesture is used to control the Dino game. The prediction callback runs asynchronously, so the main webcam loop can continue while MediaPipe processes a frame.

```mermaid
flowchart TD
    subgraph MAIN["Main webcam loop"]
        direction LR
        A[Webcam] --> B[Capture frame with OpenCV]
        B --> C[Convert BGR to RGB]
        C --> D[Create MediaPipe Image]
        D --> E[Submit frame with recognize_async]
        E --> F[Read latest_gesture using Lock]
        F --> G{Is the gesture Closed_Fist?}
        G -- Yes --> H[PyAutoGUI presses SPACE]
        G -- No --> I[No key press]
    end

    subgraph CALLBACK["Asynchronous result callback"]
        direction LR
        J[Prediction is ready] --> K[on_result callback]
        K --> L[Extract detected gesture]
        L --> M[Update latest_gesture using Lock]
    end

    E -. "Prediction is returned asynchronously" .-> J
    M -. "Shared result" .-> F
    H --> N[Chrome Dino jumps]
```

## Threading

The program uses threading because MediaPipe processes webcam frames asynchronously. This allows the main loop to keep capturing and displaying frames while the `on_result()` callback handles predictions independently. A `threading.Lock()` protects the shared `latest_gesture` variable, so the callback and the main loop do not access it at the same time.

## Requirements

- Python
- OpenCV
- MediaPipe
- PyAutoGUI

Install the required libraries:

```bash
pip install opencv-python mediapipe pyautogui
```

## How to Run

1. Clone this repository.
2. Install the required dependencies.
3. Make sure `gesture_recognizer.task` is inside the `models/` directory.
4. Run the Python script:

   ```bash
   python main.py
   ```

5. Once the script is running, open Chrome and go to `chrome://dino` to open the Dino game.
6. Make sure the Dino game window is focused so it can receive the simulated keyboard input.
7. Show a closed fist to press `SPACE` and make the Dino jump.
8. To exit, return to the webcam preview window and press `Q`.

## Technologies Used

- **Python** – Core programming language.
- **OpenCV** – Webcam access and frame processing.
- **MediaPipe** – Hand gesture recognition.
- **PyAutoGUI** – Keyboard input simulation.
- **Threading** – Safe access to shared data while handling asynchronous predictions.

## Useful Resources

- [MediaPipe Hand Landmarker Documentation](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)
- [MediaPipe Gesture Recognizer Documentation](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer)

## Acknowledgements

Feel free to use, modify, or build upon this code for your own projects. If you find it useful, I would really appreciate a mention or a link back to this repository as a reference. Thank you!
