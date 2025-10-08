![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Project Status](https://img.shields.io/badge/status-complete-brightgreen.svg)

# Raspberry Pi Speech Recognition System

This repository contains the source code for a robust, dual-mode speech recognition system designed for the Raspberry Pi. The system provides a seamless voice command interface by integrating a high-accuracy online API with a reliable offline engine, ensuring functionality across diverse connectivity scenarios.

---

## 📋 Table of Contents

- [Abstract](#-abstract)
- [System Architecture](#-system-architecture)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Performance Analysis](#-performance-analysis)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [Usage](#-usage)
- [Future Scope](#-future-scope)
- [Contributing](#-contributing)
- [Project Team](#-project-team)
- [Acknowledgments](#-acknowledgments)
- [License](#-license)

---

## 📄 Abstract

Speech recognition technology enables machines to interpret human speech and execute commands based on vocal inputs. This project implements a hybrid speech recognition system on a Raspberry Pi, a resource-constrained device, to showcase its potential in creating accessible, hands-free user interfaces. The system leverages a dual-path processing pipeline:
* **Online Recognition**: Utilizes the Google Cloud Speech-to-Text API for superior accuracy and real-time processing capabilities when an internet connection is available.
* **Offline Recognition**: Employs the open-source CMU PocketSphinx library for on-device speech-to-text conversion, guaranteeing system availability without internet access.

This dual-mode approach ensures versatility and reliability, making the system suitable for a wide range of applications from smart home automation to interactive public displays.

---

## 🏗️ System Architecture

The system is designed around a central workflow that intelligently routes audio data based on network connectivity.

1.  **Audio Capture**: A USB microphone continuously captures ambient audio.
2.  **Voice Processing**: The captured audio is sent through one of two processing paths:
    * **Online Path**: Transmits the audio data to the Google Speech API for transcription.
    * **Offline Path**: Processes the audio locally on the Raspberry Pi using the CMU PocketSphinx engine.
3.  **Command Interpretation**: The resulting text from either path is compared against a predefined command configuration file.
4.  **Action Execution**: If a valid command is recognized, the system executes the corresponding action (e.g., controlling GPIO pins, running a script) and displays the recognized text on an output screen.



---

## ✨ Key Features

* **Hybrid Processing Engine**: Guarantees uninterrupted operation by automatically switching between online and offline recognition modes.
* **High-Fidelity Transcription**: Achieves high accuracy in online mode by leveraging Google's state-of-the-art machine learning models.
* **Connectivity Independence**: Provides core functionality in remote or network-constrained environments through its robust offline engine.
* **Real-Time Responsiveness**: Optimized to run efficiently on the Raspberry Pi's limited hardware resources for interactive applications.
* **Modular and Extensible**: The Python codebase is modular, allowing for easy integration and modification for custom applications.

---

## 🛠️ Technology Stack

### Hardware
* **Processing Unit**: Raspberry Pi 4 Model B
* **Audio Input**: USB Microphone
* **Storage**: MicroSD Card (8GB or higher)

### Software & APIs
* **Operating System**: Raspberry Pi OS
* **Programming Language**: Python
* **Core Libraries**:
    * `SpeechRecognition`: A library for performing speech recognition.
    * `pyaudio`: Provides bindings for PortAudio to handle real-time audio I/O.
    * `NumPy`: A library for numerical computing in Python.
* **APIs & Engines**:
    * **Online**: Google Cloud Speech-to-Text API
    * **Offline**: CMU PocketSphinx

---

## 📊 Performance Analysis

The system was evaluated based on accuracy and latency for both operational modes. Accuracy was calculated using the Word Error Rate (WER) formula: `Accuracy = (1 - WER) * 100`.

| Metric | Online (Google API) | Offline (PocketSphinx) |
| :--- | :--- | :--- |
| **Average Accuracy** | **71.21%** | **51.24%** |
| **Average Latency** | **0.0588 seconds** | **2.9442 seconds** |

**Analysis**: The results confirm a clear trade-off. The **online mode** provides significantly higher accuracy and near-instantaneous response times, making it superior for complex language tasks. The **offline mode**, while less accurate and slightly slower due to local processing constraints, serves as a critical fallback that ensures system reliability and data privacy.

---

## 🚀 Getting Started

Follow these instructions to set up and run the project on your Raspberry Pi.

### Prerequisites

* A fully set up Raspberry Pi 4 Model B with Raspberry Pi OS installed.
* A connected USB microphone and speakers/headphones.
* Python 3.7+ installed.
* A Google Cloud Platform account with the Speech-to-Text API enabled for online mode.

### Installation

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/your-username/raspberry-pi-speech-recognition.git](https://github.com/your-username/raspberry-pi-speech-recognition.git)
    cd raspberry-pi-speech-recognition
    ```

2.  **Install System Dependencies**
    These are required for the `pyaudio` library to function correctly.
    ```bash
    sudo apt-get update && sudo apt-get upgrade
    sudo apt-get install portaudio19-dev
    sudo apt-get install flac
    ```

3.  **Create and Activate a Python Virtual Environment**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

4.  **Install Required Python Packages**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Configure Google Cloud Credentials**
    Download your service account JSON key from the Google Cloud Console. Then, set the environment variable to point to its location.
    ```bash
    export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/credentials.json"
    ```
    *Note: Add this line to your `~/.bashrc` file to make the setting permanent.*

---

## ▶️ Usage

To launch the speech recognition application:

1.  Ensure your virtual environment is activated:
    ```bash
    source venv/bin/activate
    ```

2.  Run the main application script:
    ```bash
    python main.py
    ```

The application will initialize the microphone and display a `Listening...` message in the console. Speak your commands clearly. The system will print the recognized text and execute the associated action.

---

## 🔭 Future Scope

This project can be extended in several impactful ways:

* **Home Automation**: Integrate with IoT platforms like Home Assistant or MQTT to control smart devices, lights, and thermostats.
* **Assistive Technologies**: Develop affordable voice-controlled assistive devices for the elderly or individuals with mobility impairments.
* **Voice Biometrics**: Implement speaker recognition for personalized responses or as a security layer for authentication.
* **Custom Applications**: Create voice-controlled robotics, interactive educational tools, or in-vehicle hands-free systems.

---

## 🤝 Contributing

Contributions are welcome! If you have suggestions for improvements or want to add new features, please feel free to fork the repository, create a new branch, and submit a pull request. You can also open an issue to report bugs or request features.

---

## 👥 Project Team

This project was conceived and developed by:
* M Saran Sai (21011P0418)
* M Manohar Vinay (21011P0421)
* N Preetham Sri Mohan (20011P0422)
* P Leela Venkata Kalyan (20011P0424)

---

## 🙏 Acknowledgments

We express our sincere gratitude to our project supervisor, **Dr. P. Chandrasekhar Reddy** (Professor, ECE Dept), and our Head of Department, **Dr. A. Rajani**, for their invaluable guidance and support throughout the duration of this project.

---

## 📜 License

This project is distributed under the MIT License. See the `LICENSE` file for more information.
