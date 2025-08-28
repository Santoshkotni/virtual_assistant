import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser

#text to speech engine initialization
engine=pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    print("assistent",text)
    engine.say(text)
    engine.runAndWait()

#function to take command from user

def take_command():
    listener=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...🎤")
        listener.pause_threshold = 1
        audio = listener.listen(source, phrase_time_limit=5)
    try:
        command=listener.recognize_google(audio)
        command=command.lower()
        print("you said:",command)
        return command
    except sr.UnknownValueError:
        return "none"
    except sr.RequestError:
        speak("sorry, i cannot reach. google right now")
        return " "
    

#main assistant function
def run_assistant():
    command=take_command()

    if not command:        #if empty command
        speak("i didn't catch that.please say again.")
        return
    if "time" in command:
        time=datetime.datetime.now().strftime("%I:%M %p")
        speak(f"the current time is: {time}")
    elif "date" in command:
        date=datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"the current date is: {date}")
    elif "notepad" in command:
        speak("open notepad")
        os.system("notepad")
    elif "location" in command:
        speak("opening location")
        os.system(r'explorer.exe shell:AppsFolder\Microsoft.WindowsMaps_8wekyb3d8bbwe!App')
    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("opening youtube")
    elif "hey santosh" in command or "search" in command:
        query = command.replace("hey santosh", "").replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak("opening google")
    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("I'm sorry, I didn't understand that.")

    
#main function
if __name__ == "__main__":
    speak("hello my dear friend, how can i help you?")
    while True:
        run_assistant()


