import threading
import sys
import time
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import wave
import speech_recognition as sr
from speech_recognition import AudioData

stop_event = threading.Event()

def wait_for_enter():
    input("\nPress Enter to stop recording...\n")
    stop_event.set()

def spinner():
    spinner_chars = '|/-\\'
    idx = 0
    while not stop_event.is_set():
        sys.stdout.write('\rRecording... ' + spinner_chars[idx % len(spinner_chars)])
        sys.stdout.flush()
        idx += 1
        time.sleep(0.1)
    sys.stdout.write('\rRecording stopped.          \n')


# 4. FUNCTION spinner():
#    - While stop_event is not set:
#      - Print rotating spinner in console
#      - Sleep briefly
#    - Once stopped, print "Recording stopped."

# 5. FUNCTION record_until_enter():
#    - Initialize PyAudio
#    - Open an input stream with format=paInt16, rate=16kHz, channels=1
#    - Start threads:
#        - wait_for_enter()
#        - spinner()
#    - While stop_event is not set:
#        - Read audio data from stream
#        - Append data to a list of frames
#    - Stop and close stream
#    - Combine frames into a single bytes object
#    - Return (audio_data, rate, sample_width)

# 6. FUNCTION save_audio(data, rate, width, filename="audio.wav"):
#    - Open a wave file in write-binary mode
#    - Set channels=1, setsampwidth=width, setframerate=rate
#    - Write frames (data) to file
#    - Print confirmation

# 7. FUNCTION transcribe_audio(data, rate, width, filename="transcription.txt"):
#    - Create an sr.Recognizer
#    - Convert raw data to AudioData
#    - Use Google recognizer to get text
#    - Handle errors appropriately
#    - Save result to file, print text

# 8. FUNCTION show_waveform(data, rate):
#    - Convert data to numpy array of int16
#    - Create a time axis based on sample count and rate
#    - Plot the waveform with matplotlib
#    - Show the plot

# 9. FUNCTION main():
#    - Print "Start speaking..." message
#    - Call record_until_enter() to get audio data
#    - save_audio(...) the data
#    - transcribe_audio(...) the data
#    - show_waveform(...) the data

# 10. IF __name__ == "__main__":
#    - main()

