import speech_recognition as sr
import pyttsx3
import webbrowser

recognizer = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()
def process_command(command):
    command = command.lower()
    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    else:
        speak("Sorry, I can't perform that action.")
if __name__ == "__main__":
    speak("inistializing meet assistant")

    # listen for the wake word "meet"
    # obtain audio from the microphone

    while True:
        r = sr.Recognizer()
        print("recognizing....")

        try:
                with sr.Microphone() as source:
                    print("Listening......")
                    audio = r.listen(source , timeout=5 , phrase_time_limit=2)
                word = r.recognize_google(audio)
                if(word.lower() == "hi"):
                    speak("How can I help you?")
                    #listen for further commands
                    with sr.Microphone() as source:
                        print("meet activ......")
                        audio = r.listen(source )
                        command = recognizer.recognize_google(audio)
                        print("Command:", command)
                        process_command(command)
        except sr.UnknownValueError:
                print("Google could not understand the audio")
        except sr.RequestError as e:
               print("Google error;{0}".format(e))
