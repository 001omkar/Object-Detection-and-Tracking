# 🚀 Object Detection and Tracking using YOLOv8 and SORT

A real-time Object Detection and Multi-Object Tracking project developed using **Python**, **OpenCV**, **YOLOv8**, and the **SORT (Simple Online and Realtime Tracking)** algorithm.

The application captures live video from a webcam, detects objects, draws bounding boxes around them, and assigns unique tracking IDs to each detected object in real time.

---

## 📌 Features

- 🎥 Real-time webcam video processing
- 🤖 Object detection using YOLOv8
- 📦 Bounding box visualization
- 🆔 Object tracking with unique IDs using SORT
- ⚡ Fast and efficient real-time performance
- 🖥️ Easy to run in VS Code
- 📷 Supports webcam (can also be modified for video files)

---

## 🛠️ Technologies Used

- Python
- OpenCV
- YOLOv8 (Ultralytics)
- SORT Tracker
- NumPy
- FilterPy
- LAP
- Scikit-image

---

## 📂 Project Structure

```
Object-Detection-and-Tracking
│── main.py
│── sort.py
│── requirements.txt
│── README.md
```

---

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/YourUsername/Object-Detection-and-Tracking.git
```

Go to the project folder:

```bash
cd Object-Detection-and-Tracking
```

Install all required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python main.py
```

The webcam will open automatically and begin detecting and tracking objects.

Press **Q** to close the application.

---

## 📸 Output

The application displays:

- Live webcam feed
- Object detection using YOLOv8
- Green bounding boxes
- Tracking IDs for detected objects

Example:

```
Person  ID: 1
Person  ID: 2
```

---

## 📋 Project Workflow

1. Capture video from webcam using OpenCV.
2. Detect objects in every frame using YOLOv8.
3. Extract bounding boxes and confidence scores.
4. Pass detections to the SORT tracker.
5. Assign unique tracking IDs.
6. Display the final output with bounding boxes and IDs.

---

## 📦 Requirements

- Python 3.9+
- Webcam
- Internet connection (only for the first run to download the YOLO model)

---

## 📚 Python Libraries

```
ultralytics
opencv-python
numpy
filterpy
lap
scikit-image
matplotlib
scipy
```

---

## 📖 Future Improvements

- Support multiple object classes
- Deep SORT integration
- ByteTrack implementation
- Object counting
- Speed estimation
- Video file support
- Save tracking results

---

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/YourUsername

---

## ⭐ GitHub Repository

https://github.com/YourUsername/Object-Detection-and-Tracking

If you found this project helpful, consider giving it a ⭐ on GitHub.