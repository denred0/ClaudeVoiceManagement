# 🎙️ Voice Input for Claude Code

Voice control system for Claude Code that allows you to interact with the terminal using your voice. Speak commands to select options and dictate text instead of typing.

## Features

- **Voice-to-Text**: Convert speech to text for terminal input
- **Command Recognition**: Smart recognition of common commands (numbers, yes/no, etc.)
- **Hotkey Activation**: Press `F12` to start/stop recording
- **Whisper Integration**: Uses OpenAI Whisper "small" model for accurate speech recognition
- **Multilingual Support**: Configured for Russian by default, easily switchable to English

## Prerequisites

- Python 3.8 or higher
- Microphone connected to your computer
- Windows/Linux/macOS

## Installation

### 1. Clone or download this repository

```bash
cd D:\Coding\VSCode\ClaudeVoiceManager
```

### 2. Create virtual environment (recommended)

```bash
python -m venv .venv
```

**Activate virtual environment:**

- **Windows**:
  ```bash
  .venv\Scripts\activate
  ```

- **Linux/Mac**:
  ```bash
  source .venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

**Note for PyAudio installation issues:**

- **Windows**: If PyAudio fails to install, download the wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- **Linux**: Install PortAudio first: `sudo apt-get install portaudio19-dev`
- **Mac**: Install PortAudio first: `brew install portaudio`

### 4. First run (download Whisper model)

The first time you run the script, Whisper will download the model (about 500MB for "small" model):

```bash
cd src
python voice_input.py
```

**Note**: The download may take 2-5 minutes depending on your internet speed.

## Usage

### Starting the Voice Input System

1. **In a separate terminal**, navigate to the project directory and run:

```bash
cd src
python voice_input.py
```

2. You'll see:
```
🎙️  VOICE INPUT FOR CLAUDE CODE
==================================================
⌨️  Hotkey: F12
   • Press once - start recording
   • Press again - stop and transcribe
   • Ctrl+C to exit
==================================================
✅ Ready! Press F12 to start
```

3. **Switch to your Claude Code terminal** (keep voice input running in the background)

### Recording Your Voice

1. Press `F12` to **start recording**
2. Speak your command or text
3. Press `F12` again to **stop recording**
4. The script will recognize your speech and type it automatically

## Voice Commands

### For Selecting Options

When Claude Code shows options like:
```
❯ 1. Yes
  2. Yes, allow all edits
  3. No
```

Say:
- **"один"** / **"первый"** / **"да"** → Selects option 1
- **"два"** / **"второй"** → Selects option 2
- **"три"** / **"третий"** / **"нет"** → Selects option 3

### For Text Input

Speak full sentences naturally:
- "Создай файл main.py с функцией hello world"
- "Исправь ошибку в строке 25"

**Note**: After typing the text, you need to press Enter manually to send the message to Claude Code.

## Configuration

### Change Language

Edit `src/voice_input.py` around line 132 and 254:

```python
language="ru",  # Change to "en" for English
```

### Change Whisper Model

Edit `src/voice_input.py` line 503 to use a different model:

- `tiny` - Fastest, less accurate (~40MB)
- `base` - Good balance (~150MB)
- `small` - Better accuracy (~500MB) **[Current]**
- `medium` - High accuracy (~1.5GB)
- `large` - Best accuracy (~3GB)

```python
voice_input = VoiceInput(model_size="small")
```

### Add More Command Mappings

Edit the `COMMAND_MAP` dictionary in `src/voice_input.py` (lines 27-52) to add custom voice commands for number/option selection.

## Troubleshooting

### PyAudio Installation Failed
- **Windows**: Download wheel from [unofficial binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- **Linux**: `sudo apt-get install portaudio19-dev python3-dev`
- **Mac**: `brew install portaudio`

### Microphone Not Detected
Check your system's audio settings and ensure the microphone is set as the default input device.

### Recognition Not Working
- Speak clearly and at a moderate pace
- Reduce background noise
- Try using a better model (`small` or `medium`)

### Hotkey Not Working
- Make sure the script is running with appropriate permissions
- On Linux, you may need to run with `sudo`
- Try a different hotkey combination

### "keyboard" Module Requires Admin Rights (Windows)
Run the terminal as Administrator or use an alternative method.

## How It Works

1. **Hotkey Detection**: The `keyboard` library listens for `F12`
2. **Audio Recording**: `PyAudio` captures audio from your microphone in a background thread
3. **Speech Recognition**: OpenAI Whisper "small" model transcribes the audio to text
4. **Command Parsing**: The script determines if it's a command (numbers/yes/no) or text
5. **Action Execution**: Emulates keypresses for commands or types the recognized text

## System Requirements

- **RAM**: 4GB+ (8GB recommended for "small" model)
- **Storage**: 1GB for dependencies and "small" model (~500MB for model itself)
- **Processor**: Any modern CPU (GPU optional but speeds up transcription significantly)

## License

MIT License - Feel free to modify and use as needed.

## Contributing

Contributions welcome! Feel free to submit issues or pull requests.

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for speech recognition
- [PyAudio](https://people.csail.mit.edu/hubert/pyaudio/) for audio capture
- [keyboard](https://github.com/boppreh/keyboard) for hotkey detection
