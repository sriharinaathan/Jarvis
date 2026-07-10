
import speech_recognition as sr # to recognize user speech 
import pyttsx3 #to convert text to speech 
import os
import datetime 
import subprocess # to run specific application
import sys # to stop the application 
import pywhatkit # to perform certain task on application
import pyautogui # to control mouse and keyboard 
import requests 
recognizer = sr.Recognizer()
try: 
    engine = pyttsx3.init('sapi5')
except Exception: 
    engine = pyttsx3.init() 
voices = engine.getProperty('voices')
if len(voices) > 1: 
    engine.setProperty('voice', voices[1].id)
else:
    engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170) 
engine.setProperty('volume', 1.0)
last_song = "" 
def speak(text):
    try:
        text = str(text).replace('\n', ' ').replace('*', '').strip()
        print("Jarvis:", text)  
        engine = pyttsx3.init()         # reinit every time
        voices = engine.getProperty('voices') 
        engine.setProperty('voice', voices[0].id) 
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("TTS Error:", e) 
def ask_ai(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"  

    headers = {
        "Authorization": "Bearer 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",
        "Content-Type": "application/json"
    }
    data = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [{"role": "user", "content": prompt}]
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)

        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            return "AI Error: " + response.text

    except Exception as e:
        return f"Request Failed: {e}"

def open_software(name):
    name = name.lower()

    if 'chrome' in name:
        subprocess.Popen("start chrome", shell=True)
    elif 'vscode' in name:
        subprocess.Popen(r"C:\Users\Srihari\AppData\Local\Programs\Microsoft VS Code\Code.exe")
    elif 'notepad' in name:
        subprocess.Popen(['notepad.exe'])
    elif 'calculator' in name:
        subprocess.Popen(['calc.exe'])
    else:
        speak(f"I couldn't find {name}")

def close_software(name):
    name = name.lower()

    if 'chrome' in name:
        os.system("taskkill /f /im chrome.exe")
    elif 'notepad' in name:
        os.system("taskkill /f /im notepad.exe")
    elif 'calculator' in name:
        os.system("taskkill /f /im calc.exe")
    elif 'vscode' in name:
        os.system("taskkill /f /im Code.exe")
    else:
        speak(f"No running app named {name}")

def listen_for_wake_word():
    with sr.Microphone() as source:
        print("Listening for wake word...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                text = recognizer.recognize_google(audio).lower()
                print("Heard:", text)

                if 'jarvis' in text:
                    speak("Hi bro, how can I help you?")
                    return True

            except Exception:
                pass

def cmd():
    global last_song

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            text = recognizer.recognize_google(audio).lower()
            print("You said:", text)

        except Exception:
            speak("Sorry, I didn't catch that")
            return

    if 'stop' in text:
        speak("Goodbye!")
        sys.exit()

    elif 'open' in text:
        name = text.replace('open', '').strip()
        speak(f"Opening {name}")
        open_software(name)

    elif 'close' in text:
        name = text.replace('close', '').strip() 
        speak(f"Closing {name}")
        close_software(name)

    elif 'date' in text:
        date = text.replace('date', '').strip()
        speak(f"Today's date is {datetime.datetime.now().strftime('%B %d, %Y')}") 
        
    elif 'time' in text:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The current time is {current_time}")

    elif 'search' in text:
        query = text.replace('search', '').strip()
        speak(f"Searching for {query}")
        pywhatkit.search(query)

    elif 'play' in text:
        song = text.replace('play', '').strip()
        last_song = song
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif 'pause' in text:
        pyautogui.press('space')
        speak("Paused")

    elif 'resume' in text:
        pyautogui.press('space')
        speak("Resumed")
    elif 'your name' in text:
        speak("I am Jarvis, your AI assistant")
    
    else:
        speak("Thinking...")
        answer = ask_ai(text)
        print("AI:", answer)
        if not answer:
            speak("I didn't get any response")
            return
        speak(answer)

while True:
    if listen_for_wake_word():
        while True:
            try:
                cmd()
            except SystemExit:
                sys.exit()
            except Exception as e:
                print("Error in cmd():", e)
                speak("Something went wrong, please try again") 
