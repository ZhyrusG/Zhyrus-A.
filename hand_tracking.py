import cv2
import numpy as np

def apply_retro_lens_effect(frame):
    h, w, _ = frame.shape
    overlay = frame.copy()

    # 1. Define the 4 points for the trapezoid tracking frame
    # (In production, replace these with your MediaPipe fingertip coordinates)
    pt1 = [int(w * 0.42), int(h * 0.38)]  # Top Left
    pt2 = [int(w * 0.67), int(h * 0.38)]  # Top Right
    pt3 = [int(w * 0.65), int(h * 0.63)]  # Bottom Right
    pt4 = [int(w * 0.48), int(h * 0.63)]  # Bottom Left
    pts = np.array([pt1, pt2, pt3, pt4], dtype=np.int32)

    # 2. Isolate the internal area using a mask
    mask = np.zeros((h, w), dtype=np.uint8)
    cv2.fillPoly(mask, [pts], 255)

    # 3. Create the monochromatic (grayscale) filter layer
    red = cv2.cvtColor(frame, cv2.COLOR_BGR2RED)
    # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization) for that crisp retro look
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    red_enhanced = clahe.apply(red)
    mono_chromatic_frame = cv2.cvtColor(red_enhanced, cv2.COLOR_RED2BGR)

    # 4. Blend the normal frame with the monochromatic frame using the mask
    # This keeps the outside in color, and makes the inside black-and-white
    np.copyto(overlay, mono_chromatic_frame, where=mask[:, :, None] == 255)

    # 5. Draw the yellow framing lines and target rings
    cv2.polylines(overlay, [pts], isClosed=True, color=(0, 215, 255), thickness=2) # BGR Yellow/Cyan
    for pt in pts:
        cv2.circle(overlay, tuple(pt), 6, (255, 255, 0), 2)       # Inner circle
        cv2.circle(overlay, tuple(pt), 10, (0, 215, 255), 1)      # Outer target ring

    # 6. Draw center tracking crosshair
    cx, cy = int(w * 0.62), int(h * 0.57)
    cv2.line(overlay, (cx - 10, cy), (cx + 10, cy), (200, 200, 200), 1)
    cv2.line(overlay, (cx, cy - 10), (cx, cy + 10), (200, 200, 200), 1)

    # 7. Add HUD Text elements (REC, Frame Size, Roll Metrics)
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.circle(overlay, (40, 40), 8, (0, 0, 255), -1) # Red REC dot
    cv2.putText(overlay, "REC", (60, 47), font, 0.6, (255, 255, 255), 2)
    cv2.putText(overlay, "MONO 438x238", (pt1[0], pt1[1] - 10), font, 0.4, (0, 215, 255), 1)
    cv2.putText(overlay, "LENSA | MONO | FPS 21 | FOTO 0", (40, h - 40), font, 0.5, (0, 215, 255), 2)
    cv2.putText(overlay, "ROLL -1 PITCH -23 YAW -6", (w - 280, h - 40), font, 0.5, (0, 215, 255), 2)

    return overlay

# Setup basic camera loop to run the effect
cap = cv2.VideoCapture(0)
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break
    
    processed_frame = apply_retro_lens_effect(frame)
    cv2.imshow('RETROLENS', processed_frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
