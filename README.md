# Voice Assistant Using Python

## Overview
This repository contains a **simple Python-based voice assistant script** that listens for spoken commands and performs predefined actions such as answering basic questions, searching the web, and opening map locations.

The project was built as a **learning-stage exploration** of speech recognition and text-to-speech integration. It is intentionally kept **script-based** and is **not designed as a backend service or production system**.


## What This Project Does
- Captures voice input using a microphone
- Converts speech to text using speech recognition
- Responds with synthesized speech
- Handles basic voice commands such as:
  - Asking for the assistant’s name
  - Getting the current time
  - Searching the web
  - Finding a location on Google Maps
  - Exiting the application gracefully


## How It Works (High Level)
1. The microphone captures user speech
2. Ambient noise is adjusted for better recognition
3. Speech is converted to text using Google Speech Recognition
4. The recognized command is matched against predefined actions
5. The assistant responds using text-to-speech output
6. The loop continues until the user says `exit`


## Tech Stack
- Python
- SpeechRecognition
- gTTS (Google Text-to-Speech)
- playsound


## Project Structure
```

Voice_Assistant_using_Python/
│
├── voice_assistant.py
├── requirements.txt
└── README.md

````


## Setup & Run

### Prerequisites
- Python 3.x
- Microphone access
- System-level audio dependencies (required for PyAudio)

### Installation
```bash
pip install -r requirements.txt
````

### Run the script

```bash
python voice_assistant.py
```

Speak into the microphone when prompted.
Say **`exit`** to terminate the program.



## What This Project Is NOT

This repository does **not** include:

* Backend APIs or services
* Web frameworks
* Async job processing
* Scalable or production-ready architecture
* Authentication, persistence, or deployment setup

For backend- and system-oriented projects, please refer to my **pinned repositories**.


## Why This Repository Is Public

This project is kept public to:

* Demonstrate early experimentation with voice interaction
* Show hands-on experience with speech recognition and text-to-speech
* Preserve learning progression transparently

It is **not part of my curated backend portfolio**.


## Possible Improvements (If Revisited)

* Improve command parsing and matching
* Add configuration for supported commands
* Enhance error feedback
* Extend to file-based audio input
