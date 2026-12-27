# Object Tracking System

A Python desktop application for tracking a manually selected object from a webcam using OpenCV's CSRT tracker. The Tkinter interface starts tracking and displays the live camera feed.

## Features

- Select an object in the first camera frame.
- Track its bounding box and display its vertical center.
- Divide the frame into three horizontal levels and report transitions.
- Press Q in the camera window to stop tracking.

## Setup

Install Python 3.14 and use PowerShell in the project folder.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Choose **Takibi Başlat**, select the object in the camera frame, and press Enter. A connected webcam is required.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

The test uses a synthetic frame and does not access the webcam.
