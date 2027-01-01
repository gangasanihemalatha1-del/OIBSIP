import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import sounddevice as sd
import pyttsx3
import numpy as np
import webbrowser
from datetime import datetime
import threading


# Text to Speech
engine = pyttsx3.init()
engine.setProperty("rate", 160)


def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as error:
        print("Speech Error:", error)


# Display response in GUI
def show_response(text):
    response_label.config(text=text)
    status_label.config(text="Ready")
    speak(text)


# Voice Assistant Commands
def process_command(command):
    command = command.lower().strip()

    if "hello" in command or "hi" in command:
        response = "Hello! How can I help you?"

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        response = "The current time is " + current_time

    elif "date" in command or "today" in command:
        current_date = datetime.now().strftime("%d %B %Y")
        response = "Today's date is " + current_date

    elif "search" in command:
        topic = command.replace("search", "", 1).strip()
        if topic.startswith("for "):
            topic = topic[4:]

        if topic:
            webbrowser.open(
                "https://www.google.com/search?q=" + topic.replace(" ", "+")
            )
            response = "Searching for " + topic
        else:
            response = "Please tell me what to search."

    else:
        response = "Sorry, I did not understand. Please repeat."

    root.after(0, lambda: show_response(response))


# Listen to microphone
def listen():
    listen_button.config(state="disabled")
    status_label.config(text="Listening... Speak now!")

    def record_voice():
        try:
            sample_rate = 16000
            duration = 5

            audio = sd.rec(
                int(duration * sample_rate),
                samplerate=sample_rate,
                channels=1,
                dtype="int16"
            )
            sd.wait()

            audio_bytes = audio.tobytes()
            recognizer = sr.Recognizer()

            audio_data = sr.AudioData(
                audio_bytes,
                sample_rate,
                2
            )

            command = recognizer.recognize_google(audio_data)

            root.after(
                0,
                lambda: command_label.config(
                    text="You said: " + command
                )
            )

            process_command(command)

        except sr.UnknownValueError:
            root.after(
                0,
                lambda: show_response(
                    "Sorry, I could not understand. Please repeat."
                )
            )

        except sr.RequestError:
            root.after(
                0,
                lambda: show_response(
                    "Internet connection problem. Please try again."
                )
            )

        except Exception as error:
            root.after(
                0,
                lambda: show_response(
                    "Microphone error. Please check your microphone."
                )
            )
            print(error)

        finally:
            root.after(
                0,
                lambda: listen_button.config(state="normal")
            )

    threading.Thread(target=record_voice, daemon=True).start()


# Main Window
root = tk.Tk()
root.title("Voice Assistant")
root.state("zoomed")
root.configure(bg="#17202A")

# Heading
heading = tk.Label(
    root,
    text="VOICE ASSISTANT",
    font=("Arial", 32, "bold"),
    bg="#17202A",
    fg="#00FFFF"
)
heading.pack(pady=40)

# Description
description = tk.Label(
    root,
    text="Your Personal Voice Assistant",
    font=("Arial", 18),
    bg="#17202A",
    fg="white"
)
description.pack(pady=10)

# Instructions
instructions = tk.Label(
    root,
    text="Click the button and speak for 5 seconds",
    font=("Arial", 16),
    bg="#17202A",
    fg="#F1C40F"
)
instructions.pack(pady=30)

# Listen Button
listen_button = tk.Button(
    root,
    text="🎤  START LISTENING",
    font=("Arial", 18, "bold"),
    bg="#16A085",
    fg="white",
    padx=30,
    pady=15,
    command=listen
)
listen_button.pack(pady=20)

# Command Display
command_label = tk.Label(
    root,
    text="You said: ",
    font=("Arial", 16),
    bg="#17202A",
    fg="white"
)
command_label.pack(pady=20)

# Response Display
response_label = tk.Label(
    root,
    text="Hello! I am your Voice Assistant.",
    font=("Arial", 20, "bold"),
    bg="#17202A",
    fg="#2ECC71",
    wraplength=900
)
response_label.pack(pady=30)

# Status
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 14),
    bg="#17202A",
    fg="#F1C40F"
)
status_label.pack(pady=10)

# Exit Button
exit_button = tk.Button(
    root,
    text="EXIT",
    font=("Arial", 14, "bold"),
    bg="#E74C3C",
    fg="white",
    padx=25,
    pady=10,
    command=root.destroy
)
exit_button.pack(pady=30)

root.mainloop()