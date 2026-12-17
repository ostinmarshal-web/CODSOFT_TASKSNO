
# Task 3 - Face Detection and Recognition

## Project Overview
This project is developed as part of the CodSoft Artificial Intelligence Internship.

It uses computer vision techniques to detect and recognize human faces from uploaded images using OpenCV.

## Features
- Face detection from images.
- Register individuals using photographs.
- Create a face dataset.
- Train an LBPH face recognition model.
- Recognize registered individuals.
- Identify unfamiliar faces as Unknown.
- Save recognition results as images.

## Technologies Used
- Python
- OpenCV
- NumPy
- Haar Cascade Classifier
- LBPH Face Recognizer

## Project Structure

```text
TASK_3_FACE_DETECTION/
├── dataset/
├── trainer/
├── output/
├── app.py
├── face_recognition.py
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python app.py
```

## Application Workflow

1. Register a Face: Enter a person's name and provide a photograph.
2. Train Recognition Model: Train the LBPH model using registered face samples.
3. Recognize Faces: Provide an image to identify registered people.
4. Exit: Close the application.

## How It Works

1. Haar Cascade detects faces in an image.
2. Detected faces are converted to grayscale and resized.
3. LBPH learns facial patterns from registered images.
4. The trained model predicts the identity of detected faces.
5. Unrecognized faces are labelled Unknown.

## Disclaimer
This project is intended for educational purposes. Recognition accuracy depends on image quality, lighting, facial angle, and training samples. Register individuals only with their consent.
