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

## 📚 Libraries Used — Theory

### 1. SpeechRecognition

**SpeechRecognition** is a Python library that provides a high-level interface for performing speech recognition. It acts as a **wrapper** around several speech recognition engines and APIs, abstracting away the complexity of audio processing and network communication.

#### How Speech Recognition Works (Conceptual)

Speech recognition is the process of converting spoken language (acoustic signals) into written text. At a high level, it involves:

1. **Audio Capture** — Sound waves are captured by a microphone and digitized into a stream of numerical samples (PCM audio).
2. **Pre-processing** — The raw audio is cleaned up: background noise is reduced, silence is trimmed, and the signal is normalized.
3. **Feature Extraction** — The audio is broken into short frames (~20–25 ms), and features like **Mel-Frequency Cepstral Coefficients (MFCCs)** are extracted. These features represent the spectral characteristics of speech in a way that mirrors human auditory perception.
4. **Acoustic Modelling** — A trained model (historically **Hidden Markov Models**, now typically **deep neural networks**) maps the extracted features to phonemes — the smallest units of sound in a language.
5. **Language Modelling** — A language model evaluates the probability of word sequences, helping the system choose the most likely sentence from multiple acoustic possibilities.
6. **Decoding** — The acoustic and language models are combined to produce the final text transcription.

#### Key Classes & Methods

| Class / Method | Description |
|----------------|-------------|
| `Recognizer()` | Core class — holds settings and provides recognition methods |
| `Microphone()` | Represents a microphone input source (requires PyAudio) |
| `adjust_for_ambient_noise(source, duration)` | Samples the environment to calibrate the energy threshold for silence vs. speech |
| `listen(source, timeout, phrase_time_limit)` | Captures a single utterance from the microphone and returns an `AudioData` object |
| `recognize_google(audio)` | Sends the captured audio to Google's free Web Speech API and returns the transcription |

#### Supported Engines

SpeechRecognition supports multiple backends — you can swap `recognize_google()` with any of these without changing the rest of your code:

- **Google Web Speech API** (default, free, requires internet)
- **Google Cloud Speech-to-Text** (paid, higher accuracy)
- **CMU Sphinx** (offline, open-source)
- **Microsoft Azure Speech**
- **IBM Watson Speech to Text**
- **Whisper** (OpenAI's open-source model)

> **In this project**, we use `recognize_google()`, which sends audio to Google's free Web Speech API over the internet and returns the recognized text as a string.

---

### 2. pyttsx3

**pyttsx3** (Python Text-to-Speech, version 3) is an **offline** text-to-speech conversion library. Unlike cloud-based TTS services, it works entirely on the local machine with **no internet connection required**.

#### How Text-to-Speech Works (Conceptual)

Text-to-speech (TTS) synthesis converts written text into audible speech. The process typically involves:

1. **Text Normalization** — Abbreviations, numbers, dates, and special characters are expanded into full words (e.g., "Dr." → "Doctor", "3" → "three").
2. **Linguistic Analysis** — The text is analyzed for sentence structure, parts of speech, and context to determine pronunciation and prosody (rhythm, stress, intonation).
3. **Phonetic Transcription** — Words are converted into phoneme sequences using a pronunciation dictionary or letter-to-sound rules.
4. **Prosody Generation** — The system determines pitch contours, timing, and emphasis to make the speech sound natural.
5. **Waveform Synthesis** — The final audio waveform is generated. Modern systems use one of:
   - **Concatenative synthesis** — Stitches together pre-recorded speech segments
   - **Formant synthesis** — Generates sound electronically by modelling the vocal tract
   - **Neural synthesis** — Uses deep learning models to produce highly natural-sounding speech

#### Platform-Specific Drivers

pyttsx3 delegates actual speech synthesis to the native TTS engine available on the operating system:

| OS | Driver | Underlying Engine |
|----|--------|-------------------|
| **Windows** | `sapi5` | Microsoft Speech API 5 (SAPI5) — uses the voices installed in Windows |
| **macOS** | `nsss` | Apple's NSSpeechSynthesizer framework |
| **Linux** | `espeak` | eSpeak — an open-source compact speech synthesizer |

#### Key Methods

| Method | Description |
|--------|-------------|
| `pyttsx3.init()` | Initializes the TTS engine with the appropriate platform driver |
| `engine.say(text)` | Queues text for speech synthesis |
| `engine.runAndWait()` | Processes the speech queue and blocks until all speech is complete |
| `engine.save_to_file(text, filename)` | Queues text to be saved as an audio file (e.g., MP3/WAV) |
| `engine.setProperty('rate', value)` | Sets speech rate in words per minute (default ~200) |
| `engine.setProperty('volume', value)` | Sets volume from `0.0` (silent) to `1.0` (maximum) |
| `engine.setProperty('voice', voice_id)` | Changes the voice (e.g., male/female) |

> **In this project**, pyttsx3 is used to speak user-provided text aloud via the system's default voice and save the output as an MP3 file.

---

### 3. PyAudio

**PyAudio** provides Python bindings for **PortAudio**, a cross-platform audio I/O library written in C. It enables Python programs to play and record audio by interfacing directly with the operating system's audio subsystem.

#### How Audio I/O Works (Conceptual)

Digital audio is represented as a sequence of **samples** — numerical values that describe the amplitude of a sound wave at discrete time intervals.

| Concept | Description |
|---------|-------------|
| **Sample Rate** | Number of samples captured per second (e.g., 16,000 Hz or 44,100 Hz). Higher rates capture more detail. |
| **Bit Depth** | Number of bits per sample (e.g., 16-bit). Determines the dynamic range and precision. |
| **Channels** | Mono (1 channel) or Stereo (2 channels). Speech recognition typically uses mono audio. |
| **Buffer / Chunk** | Audio is processed in small blocks (chunks) rather than one sample at a time, for efficiency. |

#### Architecture

```text
Python Application (your code)
        ↓
    PyAudio (Python bindings)
        ↓
    PortAudio (cross-platform C library)
        ↓
    OS Audio API (WASAPI / CoreAudio / ALSA)
        ↓
    Hardware (Microphone / Speakers)
```

PyAudio acts as a **bridge** — it translates Python-level calls into low-level PortAudio calls, which in turn communicate with the operating system's native audio APIs.

#### Role in This Project

PyAudio is **not imported directly** in the project code; instead, it is a **runtime dependency of SpeechRecognition**. When `sr.Microphone()` is called, the SpeechRecognition library internally uses PyAudio to:

1. Enumerate available audio input devices
2. Open an audio stream from the default microphone
3. Read raw PCM audio data in chunks
4. Pass the buffered audio to the recognizer for processing

Without PyAudio installed, `sr.Microphone()` will raise an error because the library cannot access the microphone hardware.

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
