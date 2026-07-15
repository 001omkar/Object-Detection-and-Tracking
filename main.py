import cv2
import numpy as np
from ultralytics import YOLO
from sort import Sort

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Initialize SORT Tracker
tracker = Sort(max_age=20, min_hits=3, iou_threshold=0.3)

# Open Webcam
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Detect Objects
    results = model(frame, verbose=False)

    detections = []

    for result in results:
        for box in result.boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])

            # Detect only Person (COCO class = 0)
            if class_id == 0 and confidence > 0.4:
                detections.append([x1, y1, x2, y2, confidence])

    if len(detections) > 0:
        detections = np.array(detections)
        tracks = tracker.update(detections)
    else:
        tracks = np.empty((0, 5))

    # Draw Tracking Boxes
    for track in tracks:

        x1, y1, x2, y2, track_id = map(int, track)

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"Person ID: {track_id}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

    cv2.imshow("YOLO + SORT Object Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()