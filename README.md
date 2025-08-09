# Speech to Text for AI Agent

This is a simple speech-to-text implementation that you can use as a foundation for your AI agent's voice input capabilities.

## Setup

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. On macOS, you might need to install portaudio first:
```bash
brew install portaudio
brew install flac
```

## Usage

Run the script:
```bash
python speech_to_text.py
```

The script will:
1. Listen for your voice input
2. Convert speech to text using Google's Speech Recognition service
3. Print the recognized text
4. Continue listening until you press Ctrl+C