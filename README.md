#  Computer Vision with OpenCV

A collection of Computer Vision projects developed using **Python** and **OpenCV**. This repository demonstrates fundamental image processing and video analysis techniques, including image transformations, edge detection, face detection, webcam processing, drawing operations, and video playback.

The project is designed for beginners who want to learn practical Computer Vision concepts using OpenCV.

---

#  Project Overview

This repository contains multiple Computer Vision examples implemented with OpenCV. It covers essential image processing operations, webcam applications, video processing, feature extraction, and object detection.

The projects demonstrate how digital images can be manipulated, analyzed, and processed using Python for real-world Computer Vision applications.

---

#  Features

- Load and display images
- Resize images
- Crop images
- Flip images horizontally and vertically
- Convert color spaces
- Grayscale conversion
- Edge detection using Canny
- Binary image thresholding
- Blur and Gaussian blur filters
- Median filtering
- Draw lines, rectangles, and circles
- Play video files
- Capture live webcam feed
- Face detection using Haar Cascade
- Image annotation and visualization

---

#  Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- Haar Cascade Classifier
- Computer Vision

---

#  Project Structure

```
Computer-Vision-OpenCV/
│
├── image_processing.py
├── video_processing.py
├── webcam_demo.py
├── face_detection.py
├── drawing_shapes.py
├── edge_detection.py
├── thresholding.py
├── requirements.txt
└── README.md
```

---

#  Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/computer-vision-opencv.git

cd computer-vision-opencv
```

---

## Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install opencv-python matplotlib numpy
```

---

#  Running the Project

Run any Python script:

```bash
python image_processing.py
```

or

```bash
python face_detection.py
```

---

#  Included Computer Vision Demonstrations

##  Image Processing

- Image loading
- Image display
- RGB conversion
- Image resizing
- Image cropping
- Image flipping

---

##  Video Processing

- Play video files
- Read video frames
- Frame-by-frame display
- Keyboard controls

---

##  Webcam Processing

- Live webcam capture
- Real-time display
- Exit using keyboard shortcut

---

##  Face Detection

Detect human faces using the OpenCV Haar Cascade classifier.

Features:

- Webcam face detection
- Real-time rectangle drawing
- Multiple face detection

---

##  Edge Detection

Uses the Canny Edge Detection algorithm.

```python
edges = cv2.Canny(image, 100, 200)
```

---

##  Drawing Operations

Draw graphical objects on images including:

- Lines
- Rectangles
- Circles

---

##  Color Space Conversion

Convert images between different color spaces.

Examples:

- BGR → RGB
- BGR → Grayscale
- BGR → Luv

---

##  Image Filtering

Different smoothing techniques:

- Average Blur
- Gaussian Blur
- Median Blur

---

##  Thresholding

Binary image thresholding using OpenCV.

```python
cv2.threshold()
```

---

#  Workflow

1. Load image or video.
2. Perform preprocessing.
3. Apply image transformations.
4. Detect edges or faces.
5. Display processed results.
6. Exit using keyboard controls.

---

# Applications

- Computer Vision Learning
- Image Processing
- Face Detection Systems
- Security Applications
- Smart Surveillance
- Webcam Applications
- Video Analytics
- AI Vision Projects
- Educational Projects

---

#  Future Improvements

- Object detection using YOLO
- Image segmentation
- OCR integration
- Motion detection
- Background removal
- Vehicle detection
- Face recognition
- Real-time object tracking
- Image classification using Deep Learning

---

#  Learning Outcomes

This project demonstrates:

- OpenCV fundamentals
- Digital image processing
- Video processing
- Image filtering
- Feature extraction
- Edge detection
- Face detection
- Drawing with OpenCV
- Webcam programming
- Computer Vision fundamentals

---


#  Author

Developed using Python and OpenCV to explore fundamental Computer Vision techniques, including image processing, video analysis, face detection, and real-time webcam applications.
