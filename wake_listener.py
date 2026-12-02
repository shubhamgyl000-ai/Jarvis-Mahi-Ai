
import os
import sys
import time
import subprocess
import speech_recognition as sr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JARVIS_FILE = os.path.join(BASE_DIR, "jarvis.py")

recognizer = sr.Recognizer()

print("MAHI Wake Listener Started")
print('Say "Hey Mahi" to activate.')

while True:
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            print("Waiting for Hey Mahi...")
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=4
            )

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        ).lower().strip()

        print("Heard:", text)

        if "hey mahi" in text:
            print("Starting MAHI...")

            subprocess.run(
                [sys.executable, JARVIS_FILE],
                cwd=BASE_DIR
            )

            print('MAHI closed. Say "Hey Mahi" again.')

    except sr.WaitTimeoutError:
        continue

    except sr.UnknownValueError:
        continue

    except sr.RequestError:
        print("Internet connection required. Retrying...")
        time.sleep(3)

    except OSError as error:
        print("Microphone error:", error)
        time.sleep(5)

    except KeyboardInterrupt:
        print("Wake Listener Stopped.")
        break
