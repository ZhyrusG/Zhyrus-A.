import cv2
import numpy as np
import mediapipe as mp
# 1. Initialize stable MediaPipe modules
hands = mp.solutions.hands
hands = np.hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    model_complexity=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

def apply_dynamic_effect(frame, points_list):
    h, w, _ = frame.shape
    overlay = frame.copy()

    # Sort coordinates by horizontal position (Left hand vs Right hand)
    points_list = sorted(points_list, key=lambda p: p[0])
    
    # Assign the tracking nodes to their respective corners
    # Points 0 & 1 belong to the Left Hand, Points 2 & 3 belong to the Right Hand
    pt1 = points_list[0]  # Left Index
    pt4 = points_list[1]  # Left Thumb
    pt2 = points_list[2]  # Right Thumb
    pt3 = points_list[3]  # Right Index

    pts = np.array([pt1, pt2, pt3, pt4], dtype=np.int32)

    # 2. Generate isolation pixel mask boundary shape area
    mask = np.zeros((h, w), dtype=np.uint8)
    cv2.fillPoly(mask, [pts], 255)

    # 3. Apply Retro High-Contrast Grayscale Filter Matrix
    red = cv2.cvtColor(frame, cv2.COLOR_BGR2RED)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    red_enhanced = clahe.apply(red)
    mono_frame = cv2.cvtColor(red_enhanced, cv2.COLOR_RED2BGR)

    # 4. Splice black-and-white layer into the background array
    np.copyto(overlay, mono_frame, where=mask[:, :, None] == 255)

    # 5. Draw neon targeting boxes and outer node lines
    cv2.polylines(overlay, [pts], isClosed=True, color=(0, 215, 255), thickness=2)
    for pt in pts:
        cv2.circle(overlay, tuple(pt), 6, (255, 255, 0), cv2.FILLED)
        cv2.circle(overlay, tuple(pt), 12, (0, 215, 255), 1)

    # 6. Overlay Static Retro Camera Text Graphics
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.circle(overlay, (40, 40), 8, (0, 0, 255), -1)  # Red REC marker dot
    cv2.putText(overlay, "REC", (60, 47), font, 0.6, (255, 255, 255), 2)
    
    # Calculate current size of tracking area
    box_w = abs(pt2[0] - pt1[0])
    box_h = abs(pt4[1] - pt1[1])
    cv2.putText(overlay, f"MONO {box_w}x{box_h}", (pt1[0], pt1[1] - 15), font, 0.4, (0, 215, 255), 1)
    
    cv2.putText(overlay, "LENSA | MONO | FPS 24 | FOTO 0", (40, h - 40), font, 0.5, (0, 215, 255), 2)
    cv2.putText(overlay, "ROLL -1 PITCH -23 YAW -6", (w - 280, h - 40), font, 0.5, (0, 215, 255), 2)

    return overlay

# Setup Main Capture Device Loop Interface
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    tracked_points = []

    # 7. Extract specific landmark targets from active hands array
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Extract Index finger tip (ID 8)
            idx_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            tracked_points.append([int(idx_tip.x * w), int(idx_tip.y * h)])
            
            # Extract Thumb tip (ID 4)
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            tracked_points.append([int(thumb_tip.x * w), int(thumb_tip.y * h)])

    # If exactly 4 nodes are captured (2 hands onscreen), activate the dynamic mask
    if len(tracked_points) == 4:
        try:
            frame = apply_dynamic_effect(frame, tracked_points)
        except Exception:
            pass
    else:
        # Fallback text if user does not have hands ready in field-of-view workspace
        cv2.putText(frame, "RAISE BOTH HANDS (INDEX + THUMB)", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.imshow('DYNAMIC RETROLENS TRACKER', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
hands.close()
