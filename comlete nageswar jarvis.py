import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
import webbrowser
import os 
from simple_image_download import simple_image_download as simp

r=sr.Recognizer()

phone_numbers = {"akash":"9938516727","ravi":"7205408070","muna":"9938716893"}

# Dictionary to map folder names to paths
folders = {
    "documents": "C:\\Users\\Dell",
    "downloads": "C:\\Users\\Dell\\Downloads",
    "pictures": "C:\\Users\\Dell\\Pictures",
    "music": "C:\\Users\\Dell\\Music"
}
def speak(command):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    engine.say(command)
    engine.runAndWait()

def command():
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
            print('Listening....Ask now.....')
            audioin = r.listen(source)
            my_text = r.recognize_google(audioin)
            my_text=my_text.lower()
            print(my_text)
            
            #ask to play a song
            if 'play' in my_text:
                my_text=my_text.replace('play','')
                speak('plaing' + my_text)
                pywhatkit.playonyt(my_text)

            #ask date
            elif'date' in my_text:
                today=datetime.date.today()
                speak(today)

            #ask date
            elif'time' in my_text:
                timenow=datetime.datetime.now().strftime('%H:%M')
                speak(timenow) 

            #ask detail about any person
            elif "who is" in my_text:
                person = my_text.replace('who is','')
                info = wikipedia.summary(person,1)
                speak(info)
            
            #ask phone number
            elif "phone number" in my_text:
                names = list(phone_numbers)
                print(names)
                for names in names:
                    if names in my_text:
                        print(names +"phone number is" + phone_numbers[names] )
                        speak(names +"phone number is" + phone_numbers[names] )
            # Open WhatsApp
            elif "open my whatsapp" in my_text:
                webbrowser.open("https://web.whatsapp.com/")
                speak("Opening WhatsApp")  

            elif "open youtube" in my_text:
               webbrowser.open("https://www.youtube.com/")
               speak("Opening YouTube") 

           # Open Instagram
            elif "open instagram" in my_text:
              webbrowser.open("https://www.instagram.com/")
              speak("Opening Instagram") 

           # Open face book
            elif "open facebook" in my_text:
              webbrowser.open("https://www.facebook.com/")
              speak("Opening facebook")

            # Open Arduino IDE
            elif "open arduino ide" in my_text:
             os.system("start \"\" \"C:\\Program Files (x86)\\Arduino\\arduino.exe\"")
             speak("Opening arduino IDE")    

            #open spotify
            elif "open spotify" in my_text:
                os.system("start \"\" \"C:\\Users\\Dell\\AppData\\Roaming\\Spotify\\Spotify.exe\"")
                speak("Opening Spotify")   

            # Open ChatGPT
            elif "open chat gpt" in my_text:
                webbrowser.open("https://chat.openai.com/")
                speak("Opening ChatGPT") 

            # Generate an image from Google
            elif "generate an image of" in my_text:
                query = my_text.replace("generate an image of", "").strip()
                webbrowser.open(f"https://www.google.com/search?hl=en&tbm=isch&q={query}")
                speak(f"Here are the images of {query} from Google.")   

            # Open a specific folder based on user command
            elif "open my folder" in my_text:
                for folder_name, folder_path in folders.items():
                    if folder_name in my_text:
                        os.startfile(folder_path)
                        speak(f"Opening your {folder_name} folder.")
                        break
                else:
                    speak("Folder not recognized. Please specify a valid folder.")

            #if not recognise 
            else:
             speak("please speak in proper way...")
             print("please speak in proper way...")
    except:

        print('Error in capturing microphone....')


speak("Welcome to smart technology my boss  name is NAAGESWAR  LENKA ")
while True:
 command()