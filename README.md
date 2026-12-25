# ✋ Real-Time Hand Tracking using Python & MediaPipe

A real-time hand tracking project built using **Python, OpenCV, and MediaPipe**. The application detects hands through a webcam, identifies 21 hand landmarks, and draws a hand skeleton with numbered landmark points.

## ✨ Features

- Real-time hand detection using a webcam.
- Tracks up to two hands.
- Detects all 21 landmarks on each hand.
- Draws connections between landmarks to visualize the hand skeleton.
- Displays landmark indices on the webcam feed.
- Supports horizontal frame flipping for a mirror-like experience.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **OpenCV** – Webcam access and image processing.
- **MediaPipe** – Hand detection and landmark tracking.

## 📁 Project Structure

```text
compvision/
│
├── video/
│   └── hand.py
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd compvision
```

### 2. Create and activate a virtual environment

If you're using Conda:

```bash
conda create -n hand python=3.12
conda activate hand
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python video/hand.py
```

Make sure your webcam is connected and accessible.

Press **Q** to exit the application.

## 🧠 How It Works

1. OpenCV captures frames from the webcam.
2. Each frame is flipped horizontally to create a mirror-like view.
3. The frame is converted from BGR to RGB because MediaPipe expects RGB input.
4. MediaPipe processes the image and detects hand landmarks.
5. The normalized landmark coordinates are converted into pixel coordinates.
6. OpenCV draws circles at landmark positions and lines connecting them.
7. Each landmark is labelled with its corresponding index.

## 📍 Hand Landmarks

MediaPipe detects **21 landmarks per hand**:

- 0 – Wrist
- 1–4 – Thumb
- 5–8 – Index finger
- 9–12 – Middle finger
- 13–16 – Ring finger
- 17–20 – Pinky finger

## 🚀 Future Improvements

- Add hand gesture recognition.
- Implement finger counting.
- Control system functions using hand gestures.
- Build gesture-based human-computer interaction.

---

*Built as part of my journey into Computer Vision and AI/ML.*
