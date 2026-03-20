"""
Install the SpeechRecognition
Install the PyAudio
Install text to speech
Install pyjokes
Install python wikipedia
"""

import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    command = ""
    try:
        with sr.Microphone() as source:
            print('listening...')
            voice = listener.listen(source)
            audio_data = voice
            command = listener.recognize_google(audio_data)
            command = command.lower()
            if "alexa" in command:
                command = command.replace('alexa', '')
                talk(command)
    except sr.UnknownValueError:
        talk("Sorry, I didn't catch that. Could you please repeat?")
    except sr.RequestError:
        talk("Sorry, there was an error with the speech service.")
    except Exception as e:
        print(f"Error: {e}")
    return command


def run_alexa():
    command = take_command()
    if 'play' in command:
        song = command.replace('play', '').strip()
        talk('Playing ' + song)
        pywhatkit.playonyt(song)
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        print(time)
        talk('Current time is ' + time)
    elif 'who' in command:
        person = command.replace('who', '').strip()
        try:
            info = wikipedia.summary(person, sentences=2)
            print(info)
            talk(info)
        except wikipedia.exceptions.DisambiguationError as e:
            talk("There are multiple results. Please be more specific.")
        except wikipedia.exceptions.PageError:
            talk("I couldn't find any information about that.")
    elif 'date' in command:
        talk('sorry, I have a headache')
    elif 'are you single' in command:
        talk('sorry, I am in a relationship with wifi')
    elif 'joke' in command:
        joke = pyjokes.get_joke()
        talk(joke)
    else:
        talk('Can you please say it again')


while True:
    run_alexa()

# Have fun and follow me for more such Programming Projects ;)