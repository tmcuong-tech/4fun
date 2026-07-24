import pyttsx3
import speech_recognition as sr
import datetime
import os
import cv2
import random
from requests import get
import wikipedia
import webbrowser


# text to speech
def speak(audio):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    engine.say(audio)
    print(audio)
    engine.runAndWait()
    engine.stop()

# to convert voice to text
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source, timeout=5, phrase_time_limit=5)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")

    except Exception as e:
        speak("Say that again please...")
        return "None"

    return query

# to wish
def wish():
    hour = int(datetime.datetime.now().hour)

    if hour >= 0 and hour <= 12:
        speak("Good morning sir!")
    elif hour > 12 and hour < 18:
        speak("Good afternoon sir!")
    else:
        speak("Good evening sir!")

    speak("I am Jarvis. Please tell me how I can help you today sir?")


if __name__ == "__main__":
    wish()
    while True:
        query = takeCommand().lower()

        if query == "none":
            continue

        try:
            # logic building for tasks
            if "open notepad" in query:
                os.system("start notepad")

            elif "open terminal" in query:
                os.system("start cmd")

            elif "open calculator" in query:
                os.system("start calc")

            elif "open code" in query:
                os.system("start code")

            elif "open git bash" in query:
                os.system("start git-bash")

            elif "open spotify" in query:
                spotify_path = "C:\\Users\\cuong\\AppData\\Roaming\\Spotify\\Spotify.exe"
                os.startfile(spotify_path)

            elif "open browser" in query:
                brave_path = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
                os.startfile(brave_path)

            elif "open camera" in query:
                cap = cv2.VideoCapture(0)
                while True:
                    ret, frame = cap.read()
                    cv2.imshow("Camera", frame)
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        break
                cap.release()
                cv2.destroyAllWindows()

            elif "play music" in query:
                music_dir = "C:\\Users\\cuong\\Music"
                songs = [
                    f for f in os.listdir(music_dir)
                    if f.lower().endswith((".mp3", ".wav", ".flac", ".m4a"))
                ]
                if songs:
                    song = random.choice(songs)
                    os.startfile(os.path.join(music_dir, song))
                    speak(f"Playing {song}")
                else:
                    speak("I could not find any music in your music folder")

            elif "ip address" in query:
                ip = get("https://api.ipify.org").text
                speak(f"Your IP address is {ip}")

            elif "wikipedia" in query:
                speak("Searching Wikipedia...")
                search_term = query.replace("wikipedia", "").strip()
                try:
                    results = wikipedia.summary(search_term, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError:
                    speak("There are multiple results for this. Please be more specific.")
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I could not find anything about that on Wikipedia.")

            elif "open youtube" in query:
                webbrowser.open("https://www.youtube.com")

            elif "open my github" in query:
                webbrowser.open("https://www.github.com/TranMinhCuong-Tech")

            elif "exit" in query or "bye" in query:
                speak("Goodbye sir!")
                break

        except FileNotFoundError:
            speak("I could not find the required file or folder")
        except Exception as e:
            print(f"Lỗi xảy ra: {e}")
            speak("Sorry, something went wrong")