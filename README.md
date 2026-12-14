# HandSlides

<p align="center">
  <strong>Touchless presentation control using camera and hand tracking.</strong>
  <br>
  A hand tracking presentation controller built with Python, MediaPipe and OpenCV.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/MediaPipe-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="MediaPipe">
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="PySide6">
  
</p>

---

## Overview

**HandSlides** is a gesture-based presentation controller that allows you to present your PowerPoint presentations without touching your keyboard or mouse.

Using your webcam and Google's MediaPipe Gesture Recognizer, HandSlides detects hand gestures in real time and translates them into actions in PowerPoint.
## Gesture Controls

| Gesture | Action | Keyboard Shortcut |
|:---:|---|:---:|
| 🖐️ Open Palm | Next slide | `→` |
| ✌️ Victory | Previous slide | `←` |
| 👍 Thumbs Up | Start presentation | `F5` |
| 👎 Thumbs Down | End presentation | `ESC` |

Gestures must stay stable for few frames before action is triggered.

## Installation

### Requirements

- Python
- A working webcam
- Windows or Linux desktop environment
- Git

### 1. Clone the repository

```bash
git clone https://github.com/HARMSTONE/HandSlides.git
cd HandSlides
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run HandSlides

```bash
python src/hand_tracking.py
```

Make sure your webcam is connected and the required models are present in the `assets` directory.

## Project Structure

```text
HandSlides/
│
├── assets/
│   └── gesture_recognizer.task
│
├── src/
│   ├── hand_tracking.py
│   └── overlay.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Dependencies

| Library | Purpose |
|---|---|
| MediaPipe | Hand tracking and gesture recognition |
| OpenCV | Webcam input and image processing |
| PyAutoGUI | Keyboard input simulation |
| PySide6 | Floating desktop overlay |

## Controls

| Key | Function |
|:---:|---|
| `Q` | Quit HandSlides |
| `ESC` | Quit HandSlides / end presentation |
| `G` | Print recognized gestures |
| `P` | Print hand landmark coordinates |

## Project Status


The basic gesture recognition and presentation control functionality works. This project was created as part of a **submission**, so it **may or may not receive more features and improvements**.

## License

This project is open source. See the repository for licensing information.