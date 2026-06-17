# 🎙️ Convert Speech to Text & Text to Speech

A Python utility that provides **bidirectional conversion** between speech and text — capture spoken words via microphone and convert them to text, or transform typed text into spoken audio.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎤 **Speech to Text** | Real-time microphone capture with Google Speech Recognition |
| 🔊 **Text to Speech** | Convert any text input to spoken audio using `pyttsx3` |
| 💾 **Audio Export** | Save generated speech as an MP3 file |
| 🔁 **Continuous Listening** | Keeps listening until you say "exit" |
| 🛡️ **Error Handling** | Graceful handling of timeouts, unrecognized audio, and API errors |
| 🎚️ **Ambient Noise Adjustment** | Automatically calibrates for background noise |

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

> **Note (Windows):** If `pyaudio` fails to install, download the appropriate `.whl` file from [Unofficial Windows Binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it manually:
> ```bash
> pip install PyAudio‑0.2.14‑cp311‑cp311‑win_amd64.whl
> ```

### 2. Run Speech to Text

```bash
python "Speech to Text.py"
```

- Speak into your microphone — the program prints what you say.
- Say **"exit"** to stop the program.

### 3. Run Text to Speech

```bash
python "Text to Speech.py"
```

- Type any text when prompted — the program speaks it aloud.
- The audio is also saved as `output_audio.mp3` in the project directory.

---

## 📁 Project Structure

```text
Convert Speech to Text and Text to Speech/
│
├── Speech to Text.py   # Microphone → Text (Google Speech Recognition)
├── Text to Speech.py   # Text → Spoken Audio (pyttsx3 + MP3 export)
└── README.md           # This file
```

---

## 🧠 How It Works

### Speech to Text (`Speech to Text.py`)

```text
🎤 Microphone → Ambient Noise Calibration → Audio Capture → Google Speech API → Text Output
```

1. Opens the default microphone using `speech_recognition`
2. Calibrates for ambient noise (1 second)
3. Listens for speech (5-second timeout, 5-second phrase limit)
4. Sends captured audio to **Google Speech Recognition API** for transcription
5. Prints the recognized text — loops until the user says **"exit"**

### Text to Speech (`Text to Speech.py`)

```text
⌨️ Text Input → pyttsx3 Engine → 🔊 Spoken Audio + 💾 MP3 File
```

1. Prompts the user for text input
2. Uses the `pyttsx3` offline TTS engine to speak the text aloud
3. Saves the spoken audio as `output_audio.mp3`

---

## 📋 Tech Stack

| Technology | Purpose |
|------------|---------|
| **[SpeechRecognition](https://pypi.org/project/SpeechRecognition/)** | Captures microphone audio and interfaces with Google Speech API |
| **[pyttsx3](https://pypi.org/project/pyttsx3/)** | Offline text-to-speech synthesis (no internet required) |
| **[PyAudio](https://pypi.org/project/PyAudio/)** | Audio I/O stream for microphone access |

---

## ⚙️ Configuration

### Speech to Text — Adjustable Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `duration` (ambient noise) | `1` sec | Time to calibrate for background noise |
| `timeout` | `5` sec | Max wait time before raising `WaitTimeoutError` |
| `phrase_time_limit` | `5` sec | Max duration of a single spoken phrase |

### Text to Speech — Customization

You can customize the `pyttsx3` engine by adding these lines before `engine.say(...)`:

```python
# Change speech rate (default is ~200 wpm)
engine.setProperty('rate', 150)

# Change volume (0.0 to 1.0)
engine.setProperty('volume', 0.9)

# Change voice (0 = male, 1 = female on most systems)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
```

---

## 🛡️ Error Handling

| Error | Cause | Response |
|-------|-------|----------|
| `WaitTimeoutError` | No speech detected within timeout | Prints message, continues listening |
| `UnknownValueError` | Audio captured but not understood | Prints message, continues listening |
| `RequestError` | Google API unreachable or returned error | Prints error details, continues listening |
| `KeyboardInterrupt` | User presses `Ctrl+C` | Gracefully exits the program |

---

## 📌 Requirements

- **Python 3.8+**
- **Microphone** (for Speech to Text)
- **Speakers** (for Text to Speech)
- **Internet connection** (for Speech to Text — uses Google's API)

---

## 📄 License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).

---

Built with ❤️ using Python
