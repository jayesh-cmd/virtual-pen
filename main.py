import cv2
import mediapipe as mp
import numpy as np
import colorsys
import random

def get_rainbow_color_from_hue(hue):
    r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    return (int(b * 255), int(g * 255), int(r * 255))

def main():
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    hands = mp_hands.Hands(
        max_num_hands=1,
        model_complexity=1,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    cap = cv2.VideoCapture(1)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # Each stroke consists of a list of points and their corresponding colors
    strokes = []
    current_stroke = []
    current_colors = []
    
    drawing = False
    hue = random.random()

    sx, sy = None, None

    print("=== Control Guide ===")
    print("Pinch (Index Finger + Thumb) to draw.")
    print("Press 'c' or Spacebar to clear the canvas.")
    print("Press 'q' or ESC to quit.")
    print("=====================")

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            break

        # Flip horizontally for selfie-view
        image = cv2.flip(image, 1)
        h, w, _ = image.shape

        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)

        # Create dark overlay similar to the HTML rgba(10, 6, 2, 0.85) background
        dark_bg = np.full((h, w, 3), (2, 6, 10), dtype=np.uint8)
        blend = cv2.addWeighted(image, 0.15, dark_bg, 0.85, 0)

        # Draw all past strokes
        for stroke in strokes:
            pts = stroke['points']
            cols = stroke['colors']
            for j in range(1, len(pts)):
                cv2.line(blend, pts[j-1], pts[j], cols[j], 6)

        # Draw current active stroke
        if len(current_stroke) > 1:
            for j in range(1, len(current_stroke)):
                cv2.line(blend, current_stroke[j-1], current_stroke[j], current_colors[j], 6)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Faint hand skeleton map
                mp_drawing.draw_landmarks(
                    blend,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=1, circle_radius=2),
                    mp_drawing.DrawingSpec(color=(150, 208, 245), thickness=1)
                )

                ind = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
                thumb = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
                
                rx, ry = int(ind.x * w), int(ind.y * h)
                tx, ty = int(thumb.x * w), int(thumb.y * h)

                if sx is None:
                    sx, sy = rx, ry
                else:
                    # Smoothing coordinates
                    sx += (rx - sx) * 0.45
                    sy += (ry - sy) * 0.45
                
                px, py = int(sx), int(sy)
                
                # Check distance between index and thumb to toggle pinch gesture
                distance = np.sqrt((rx - tx)**2 + (ry - ty)**2)
                is_pinching = distance < 40  # Pinch threshold
                
                if is_pinching:
                    if not drawing:
                        # Started drawing
                        drawing = True
                        current_stroke = []
                        current_colors = []
                        hue = random.random()
                    
                    cv2.circle(blend, (px, py), 6, (255, 255, 255), -1)
                    current_stroke.append((px, py))
                    
                    # Compute shifting rainbow color
                    hue += 0.015
                    if hue > 1.0:
                        hue -= 1.0
                    col = get_rainbow_color_from_hue(hue)
                    current_colors.append(col)
                else:
                    if drawing:
                        # Stopped drawing
                        drawing = False
                        if len(current_stroke) > 0:
                            strokes.append({'points': current_stroke, 'colors': current_colors})
                            current_stroke = []
                            current_colors = []
                            
                    # Show indicator when not drawing
                    cv2.circle(blend, (px, py), 6, get_rainbow_color_from_hue(hue), -1)
        else:
            sx, sy = None, None
            if drawing:
                drawing = False
                if len(current_stroke) > 0:
                    strokes.append({'points': current_stroke, 'colors': current_colors})
                    current_stroke = []
                    current_colors = []

        cv2.imshow('Ramadan Pen (Python)', blend)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27 or key == ord('q'): # ESC or q
            break
        elif key == ord('c') or key == ord(' '):
            strokes = []
            current_stroke = []
            current_colors = []

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
