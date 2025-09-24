import datetime
import os
import sys
import time
import webbrowser
import pyautogui
import pyttsx3
import speech_recognition as sr
import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import random
import numpy as np
import  psutil
#from elevenlabs import set_api_key, generate, play_audio
#from api_key import api_key_data
#set_api_key(api_key_data)


#def engine_talk(query):
 #   audio = generate(
  #      text = query,
   #     voice = 'Grace',
    #    model="eleven_monolingual_v1"
    #)
    #play_audio(audio)

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenziers = pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoders = pickle.load(encoder_file)


def initialize_engine():
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty('voices') 
    engine.setProperty('voice', voices[1].id)
    rate  = engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    volume = engine.getProperty('volume')
    engine.setProperty('volume', volume+0.25)
    return engine

def speak(text):
    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()

def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r . adjust_for_ambient_noise(source, duration=0.5)
        print("Listening.....",end="", flush=True)
        r.pause_threshold=1.0
        r.phrase_threshold=0.3
        r.simple_rate=48000
        r.dynamic_energy_threshold=True
        r.operation_timeout=5
        r.non_speaking_duration=0.5
        r.dynamic_energy_adjustment=2
        r.energy_threshold=4000
        r.phrase_time_limit = 10
        #print(sr.Microphone.list_microphone_names())
        audio = r.listen(source)
    try:
        print("Recognizing....",end="", flush=True)
        query = r.recognize_google(audio, language='en-in')
        print("\r" ,end="", flush=True)
        print(f"user sai: {query}\n")
    except Exception as e:
        print("say that again please")
        return "None"
    return query

def cal_day():
    day = datetime.datetime.today().weekday() +1
    day_dict={
        1:"monday",
        2:"tuesday",
        3:"wednesday",
        4:"thrusday",
        5:"friday",
        6:"saturday",
        7:"sunday"
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(day_of_week)
    return day_of_week

def wishme():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I:%M:%p")
    day = cal_day()

    if(hour>=0) and (hour<=12) and ('AM' in t):
        speak(f"Good Morning Thanuj, it's  {day} and the time is {t}")
    elif(hour>=12) and (hour<=16) and ('PM' in t):
        speak(f"Good Afternoon Thanuj, it's  {day} and the time is {t}")
    else:
        speak(f"Good Evening Thanuj, it's  {day} and the time is {t}")

def social_media(command):
    if 'facebook' in command:
        speak("opening Your facebook")
        webbrowser.open("https://www.facebook.com/")
    elif 'Whatsapp' in command:
        speak("opening your whatsapp")
        webbrowser.open("http://web.whatsapp.com/")
    elif 'discord' in command:
        speak("opening your discord")
        webbrowser.open("http://discord.com/")
    elif 'Instagram' in command:
        speak("opening your Instagram")
        webbrowser.open("http://instagram.com/")
    else:
        speak("No result found")

def Schedule():
    day = cal_day().lower()
    speak("Thanuj Today Schedule is")
    week={
    "monday": "Thanuj, you have python class in morning at 10:00 am and evening SQL class at 12:30 pm",
    "tuesday": "Thanuj, you have SQL class in morning at 10:00 am and evening Python class at 12:30 pm",
    "wednesday": "Thanuj, you have python class in morning at 10:00 am and evening SQL class at 12:30 pm",
    "thursday": "Thanuj, you have Excel class in morning at 10:00 am and evening Python class at 12:30 pm",
    "friday": "Thanuj, you have python class in morning at 10:00 am and evening SQL class at 12:30 pm",
    "saturday": "Thanuj, you have Communication class in morning at 10:00 am and evening SQL class at 12:30 pm",
    "sunday": "Thanuj, happy to announce you toady was Sunday funday enjoy the day"
    }
    if day in week.keys():
        speak(week[day])


def openApp(command):
    if "calculator" in command:
        speak("opening calculator")
        os.startfile('C:\\Windows\\System32\\calc.exe')
    elif "notepad" in command:
        speak("opening notepad")
        os.startfile('C:\\Windows\\System32\\notepad.exe')
    elif "paint" in command:
        speak("opening paint")
        os.startfile('C:\\Windows\\System32\\mspaint.exe')

def closeApp(command):
    if "calculator" in command:
        speak("Closing calculator")
        os.system('taskkill /f /im calc.exe')
    elif "notepad" in command:
        speak("Closing notepad")
        os.system('taskkill /f /im notepad.exe')
    elif "paint" in command:
        speak("Closing paint")
        os.system('taskkill /f /im mspaint.exe')

def  browsing(query):
    if 'google' in query:
        speak("Boss, what should i search on google..")
        s = command().lower()
        webbrowser.open(f"{s}")
   # elif 'edge' in query:
    #    speak("opening your microsoft edge")
     #   os.startfile("C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def condition():
    usage = str(psutil.cpu_percent())
    speak("CPU is at {usage} percentage")
    battery = psutil.sensors_battery()
    percentage = battery.percent
    speak(f"Boss our system have {percentage} percentage battery")

    if percentage>=80:
        speak("Boss we could have enough charge to continue work")
    elif percentage<=30:
        speak("Boss battery is to low please charge the system")
    else:
        speak("Boss we have too much low power so  please charge the syetm otherwise syetem will turn off...")

            
if __name__ == "__main__":
    wishme()
    #engine_talk("Allow me to introduce myself I am Friday, the Virtual artificial intelligence and I'm here to assit you with a varity of tasks as best I can,24 hours a day seven days a weekj")
    while True:
        query = command().lower()
        #query = input("Enter the  your command->")
        if ('facebook' in query) or ('discord' in query) or ('Whatsapp' in query) or ('Instagram' in query):
            social_media(query)
        elif ("Institute Time Table" in query) or ("Schedule" in query):
            Schedule()
        elif ("Volume up" in query) or ("increase volume" in query):
            pyautogui.press("Volumeup")
            speak("Volume increased")
        elif ("Volume down" in query) or ("decrease volume" in query):
            pyautogui.press("Volumedown")
            speak("Volume decreased")
        elif ("Volume mute" in query) or ("mute the sound" in query):
            pyautogui.press("Volumemute")
            speak("Volume muted")
        elif ("open calculator" in query) or ("open notepad" in query) or ("open paint" in query):
            openApp(query)
        elif ("close calculator" in query) or ("close notepad" in query) or ("close paint" in query):
            closeApp(query)
        elif ("what" in query) or ("who" in query) or ("how" in query) or ("hi" in query) or ("thanks" in query) or ("hello" in query) or ("" in query):  
                padded_sequences = pad_sequences(tokenziers.texts_to_sequences([query]), maxlen=20,truncating='post')
                result = model.predict(padded_sequences)
                tag = label_encoders.inverse_transform([np.argmax(result)])

                for i in data['intents']:
                    if i['tag'] == tag:
                        speak(np.random.choice(i['responses']))
        elif ("open google" in query) or ("open edge" in query):
            browsing(query)
        elif ("system condition" in query) or  ("condition of the system" in query):
            speak("checking the system condition")
            condition()
        elif "exit" in query:
            sys.exit()
        

#speak("Hello,I'M friday")