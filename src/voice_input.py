#!/usr/bin/env python3
"""
Voice Input for Claude Code
Voice control for Claude Code with command and text input support
"""

import os
import re
import tempfile
import time
import wave
import threading

import keyboard
import pyaudio
import whisper

# Settings
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK = 1024

# Command dictionary for recognition
COMMAND_MAP = {
    # Numbers
    'один': '1',
    'первый': '1',
    'раз': '1',
    'два': '2',
    'второй': '2',
    'три': '3',
    'третий': '3',
    'четыре': '4',
    'четвертый': '4',
    'пять': '5',
    'пятый': '5',

    # Answers
    'да': '1',
    'yes': '1',
    'нет': 'esc',
    'no': 'esc',
    'отмена': 'esc',
    'cancel': 'esc',

    # Special keys
    'энтер': 'enter',
    'enter': 'enter',
    'эскейп': 'esc',
    'escape': 'esc',
    'назад': 'esc',
}


class VoiceInput:
    """Voice input system"""

    def __init__(self, model_size="base"):
        """
        Initialize voice input system
        model_size: tiny (fastest), base (balanced), small, medium, large
        """
        print(f"🔄 Loading Whisper model ({model_size})...")
        self.model = whisper.load_model(model_size)
        print("✓ Model loaded!")
        self.is_recording = False
        self.audio_interface = None
        self.stop_event = threading.Event()
        self.recording_thread = None

    def record_audio(self):
        """Record audio from microphone"""
        self.audio_interface = pyaudio.PyAudio()

        try:
            stream = self.audio_interface.open(
                format=pyaudio.paInt16,
                channels=CHANNELS,
                rate=SAMPLE_RATE,
                input=True,
                frames_per_buffer=CHUNK
            )
        except Exception as e:
            print(f"❌ Microphone access error: {e}")
            self.audio_interface.terminate()
            return None

        print("\n🎤 Recording... (press F12 to stop)")
        frames = []

        self.stop_event.clear()
        try:
            while not self.stop_event.is_set():
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
        except Exception as e:
            print(f"⚠️  Recording error: {e}")

        print("⏹️  Recording stopped")

        stream.stop_stream()
        stream.close()
        self.audio_interface.terminate()

        if not frames:
            return None

        # Save to temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        wf = wave.open(temp_file.name, 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(self.audio_interface.get_sample_size(pyaudio.paInt16))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b''.join(frames))
        wf.close()

        return temp_file.name

    def transcribe(self, audio_file):
        """Speech recognition"""
        if not audio_file or not os.path.exists(audio_file):
            return None

        print("🔄 Transcribing...")
        try:
            result = self.model.transcribe(
                audio_file,
                language="ru",  # Change to "en" for English
                fp16=False
            )
            text = result['text'].strip()

            # Delete temporary file
            try:
                os.unlink(audio_file)
            except:
                pass

            return text
        except Exception as e:
            print(f"❌ Recognition error: {e}")
            return None

    def parse_command(self, text):
        """
        Determine if text is a command or regular text
        Returns: (is_command, action)
        """
        if not text:
            return False, None

        text_lower = text.lower().strip()

        # Check for short commands (1-3 words)
        words = text_lower.split()
        if len(words) <= 3:
            for word in words:
                # Remove punctuation
                clean_word = re.sub(r'[^\w\s]', '', word)
                if clean_word in COMMAND_MAP:
                    return True, COMMAND_MAP[clean_word]

        # If no command found, treat as regular text
        return False, text

    def execute_action(self, is_command, action):
        """Execute action: key emulation or text input"""
        if not action:
            return

        time.sleep(0.3)  # Small delay

        if is_command:
            print(f"⌨️  Pressing key: {action}")
            keyboard.press_and_release(action)
        else:
            print(f"📝 Typing text: {action}")
            keyboard.write(action, delay=0.01)

    def record_and_process(self):
        """Record audio and process it in a separate thread"""
        audio_file = self.record_audio()
        if audio_file:
            text = self.transcribe(audio_file)
            if text:
                print(f"✓ Recognized: '{text}'")
                is_command, action = self.parse_command(text)
                self.execute_action(is_command, action)
            else:
                print("❌ Failed to recognize speech")

        # Reset recording state
        self.is_recording = False

    def toggle_recording(self):
        """Toggle recording on/off with F12"""
        if not self.is_recording:
            # Start recording
            self.is_recording = True
            self.recording_thread = threading.Thread(target=self.record_and_process)
            self.recording_thread.daemon = True
            self.recording_thread.start()
        else:
            # Stop recording
            self.stop_event.set()


def print_help():
    """Print help information"""
    print("\n" + "="*70)
    print("📖 HELP")
    print("="*70)
    print(f"\n📌 Hotkey: F12")
    print(f"   Press F12 to start/stop recording")

    print("\n📌 For text input:")
    print("   Speak full sentences, for example:")
    print('   "Create main.py file with hello world function"')

    print("\n📌 For selecting options say:")
    print("   • Numbers: 'один', 'два', 'три'...")
    print("   • Or: 'первый', 'второй', 'третий'...")
    print("   • Agree: 'да', 'yes'")
    print("   • Decline: 'нет', 'no', 'отмена', 'escape'")

    print("\n📌 Command examples:")
    print("   You say: 'первый'  →  presses '1'")
    print("   You say: 'да'      →  presses '1'")
    print("   You say: 'нет'     →  presses 'Esc'")
    print("="*70 + "\n")


def main():
    print("\n" + "="*70)
    print("🎙️  VOICE INPUT FOR CLAUDE CODE")
    print("="*70)
    print(f"\n⌨️  Hotkey: F12")
    print("   • Press F12 to start recording")
    print("   • Press F12 again to stop and transcribe")
    print("   • Ctrl+C to exit")
    print("="*70)

    try:
        voice_input = VoiceInput(model_size="small")

        # Register F12 hotkey
        keyboard.add_hotkey('f12', voice_input.toggle_recording, suppress=True)

        print("\n✅ Ready! Press F12 to start\n")

        # Show help on first launch
        print_help()

        # Wait for Ctrl+C
        keyboard.wait()

    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
