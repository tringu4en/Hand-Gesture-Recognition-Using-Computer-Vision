# Real-Time Hand Gesture to Speech Translator

[![Project Status: Prototype Completed](https://img.shields.io/badge/Status-Prototype_Completed-green)](Docs/Report.pdf)
[![Category: Hardware](https://img.shields.io/badge/Category-Biomedical_Device-blue)](Docs/Report.pdf)

## Overview
This project is an assistive technology application designed to facilitate communication for the deaf and mute community. It uses Computer Vision and Machine Learning to translate hand gestures into text and audible speech in real-time.

Built with **Google MediaPipe** and **OpenCV**, the system detects hand landmarks, classifies gestures into alphabets, and constructs sentences that are spoken aloud using a Text-to-Speech (TTS) engine.

## Key Features
* **Real-Time Recognition:** Utilizes MediaPipe's optimized `GestureRecognizer` task for low-latency performance.
* **Noise Reduction & Stability:** Implements a custom "stability check" algorithm that requires a gesture to be held for 20 consecutive frames before registering. This prevents flickering and false positives.
* **Text-to-Speech (TTS):** Integrated `pyttsx3` engine to vocalize the constructed sentences immediately.
* **Dynamic Editing:** Can create any words from individual letters

## Tech Stack
* **Language:** Python 3.x
* **Vision Framework:** MediaPipe, OpenCV (`cv2`)
* **Audio Engine:** gTTS (Google Text-to-Speech)
* **Model:** Custom trained `gesture_recognizer.task` (MediaPipe Task Bundle)
* **Standard Libraries:** `argparse`, `sys`, `time`, `os`

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/tringu4en/Hand-Gesture-Recognition-Using-Computer-Vision.git](https://github.com/tringu4en/Hand-Gesture-Recognition-Using-Computer-Vision.git)
    ```

2.  **Navigate to the Code directory:**
    *Note: Quotes are required because the folder names contain spaces.*
    ```bash
    cd "Hand-Gesture-Recognition-Using-Computer-Vision/Version for PC/Code"
    ```

3.  **Install dependencies:**
    *Note: This project requires `gTTS` for audio and `mediapipe` for vision.*
    ```bash
    pip install opencv-python mediapipe gTTS
    ```
## Usage

1.  Ensure the model file `gesture_recognizer.task` is in the same directory as the script.
2.  Run the application:
    ```bash
    python main.py
    ```
3.  **Operation:**
    * Show your hand to the camera.
    * Hold a gesture for approximately 1 second (20 frames) to register the character.
    * The recognized text will appear on the screen and be spoken automatically.
    * Holding "Number 5 gesture" will start the word assembles function
    * Any letters after that used to make a word
    * Stop by holding "Number 5 gesture" again, and program will sound that word.

 4.  **Shortcut:**
   * a is run
   * z is stop
   * e is switch to English
   * v is switch to Vietnamese
   * t is start typing
   * f is shut down completely, cannot be reopened

## Project Structure
* `main.py`: The core application script handling video capture, inference, and TTS logic.
* `gesture_recognizer.task`: The pre-trained machine learning model bundle used for gesture classification.
