# Virtual Pen

A Python-based virtual pen that allows you to draw on your screen using hand gestures recognized by your webcam! The project uses MediaPipe for hand tracking and OpenCV for rendering the drawing interface.

## Requirements

The project dependencies are listed in `requirements.txt`. You can install them using pip:

```bash
pip install -r requirements.txt
```

## How to Use

1. **Install Requirements**: Ensure you have installed the required libraries from `requirements.txt`.
2. **Run the Script**: Open your terminal or command prompt in the project directory and run:
   ```bash
   python main.py
   ```
3. **Controls**:
   - **Draw**: Bring your Index finger and Thumb close together (Pinch gesture) to start drawing on the screen. The color will smoothly shift through the rainbow!
   - **Clear Canvas**: Press `c` or `Spacebar` on your keyboard to clear all strokes.
   - **Quit**: Press `q` or `ESC` to close the application.

## Troubleshooting Camera Issues

If the window does not appear, crashes immediately, or your camera does not turn on, you might need to change the camera module index in the code. 

1. Open `main.py` in your text editor.
2. Go to line **22** and look for this line of code:
   ```python
   cap = cv2.VideoCapture(1)
   ```
3. Change the number `1` inside `VideoCapture()` to match your camera module:
   - `0`: Usually the default built-in laptop webcam.
   - `1`: Usually an external USB webcam or an action camera.
   - `2` or higher: Additional external cameras or virtual camera software (like OBS Virtual Camera).
4. Save the file and run `python main.py` again.
