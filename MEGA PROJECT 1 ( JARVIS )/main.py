import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_sphinx(audio)


            print("You said:", command)
            return command.lower()
        except sr.UnknownValueError:
            return "Sorry, I didn't understand"
        except sr.RequestError:
            return "Speech service error"

if __name__ == "__main__":
    speak("Hey, I'm Meet. How can I help you?")
    text = listen()
    speak(text)

    while True:
        with sr.Microphone() as source:
            print("Listening......")
            audio = recognizer.listen(source)

            try:
                command = recognizer.recognize_sphinx(audio)
                print("You said:", command)
            except sr.UnknownValueError:
                print("Sphinx could not understand the audio")
            except sr.RequestError as e:
                print(f"Sphinx error: {e}")
