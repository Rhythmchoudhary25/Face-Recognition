# Face Recognition — Overview & Quick Guide

## Project overview

This repository contains a small local face-recognition demo written in Python. It allows you to:

* collect or use existing face images,
* directly run a recognition script on a webcam feed or on an image,
* see bounding boxes and labels for recognized faces.

The implementation uses OpenCV and the `face_recognition` library (built on top of dlib) for face detection and recognition. It’s designed as a lightweight project to test face recognition locally.

---

## Quick-start guide

### Steps

1. **Clone the repository**

```bash
$ git clone https://github.com/Rhythmchoudhary25/Face-Recognition.git
$ cd Face-Recognition
```

2. **Create and activate a virtual environment**

3. **Install dependencies**

```bash
(venv) $ pip install opencv-python numpy face_recognition
```

4. **Prepare images**

Place your known face images inside a folder (e.g. `data/known_faces/`) and test images in another (e.g. `data/test_images/`). Each person should have at least one labeled image file.

Example:

```
data/known_faces/Alice.jpg
data/known_faces/Bob.jpg
data/test_images/group_photo.jpg
```

5. **Run recognition**

Run the recognition script provided in the repo (replace filename if different):

```bash
(venv) $ python recognize.py
```

* If using webcam, it will open a live feed, detect faces, and label them if they match known faces.
* If running on test images, it will process the image and print/show results.

---



This guide is simplified since no embedding/training step is present — you just supply images and run recognition directly.


## Some Screenshots

<img width="1903" height="1023" alt="Screenshot 2025-09-24 155957" src="https://github.com/user-attachments/assets/6619b9be-1ffa-46fe-a618-cad8a246fc51" />
<img width="1909" height="1020" alt="Screenshot 2025-09-24 160020" src="https://github.com/user-attachments/assets/16d8897c-a95c-4a32-b768-937e1705c7c7" />
<img width="1910" height="1014" alt="Screenshot 2025-09-24 160235" src="https://github.com/user-attachments/assets/22be63e3-95ca-4deb-901f-18f564012873" />


