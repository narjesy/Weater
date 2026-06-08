import requests
import os
from dotenv import load_dontenv

load_dontenv()
API_KEY=os.getenv("API_KEY")

def get_weather(city):
     url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=fa"
     try:
          response=requests.get(url)
          data=response.json()
          
          if data["cod"]==200:
               temp=data["main"]["temp"]
               desc=data["weather"][0]["description"]
               humidity=data["main"]["humidity"]
               print(f"\n city: {city}")
               print(f"\n temp: {temp}")
               print(f"\n desc: {desc}")
               print(f"\n humidity: {humidity}%")
          else:
               print("the name of the city is wrong!Try again!")
     except Exception as e:
          print("Error connecting to the Internet or API")

print("⛅ weather app ")
city=input("Enter the city name in english.For example:(tehran) =").strip()
get_weather(city)

while True:
     city=input("Enter the city name (or 'exit')").strip()
     if city.lower()=="exit":
         break
     get_weather(city)