import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder
from datetime import datetime
import requests
import pytz

def get_weather():
    try:
        city = textfield.get().strip()
        if not city:
            raise ValueError("empty city")

        # Geocode
        geolocator = Nominatim(user_agent="geo_exercise_app")
        location = geolocator.geocode(city)
        if not location:
            raise ValueError("city not found")

        lat = location.latitude
        lng = location.longitude

        # Timezone
        tzfinder = TimezoneFinder()
        tzname = tzfinder.timezone_at(lat=lat, lng=lng)
        if not tzname:
            raise ValueError("timezone not found")

        # UI: شهر و زمان
        city_label.config(text=city.title())
        time_label.config(text="LOCAL TIME")
        local_time = datetime.now(pytz.timezone(tzname))
        clock_label.config(text=local_time.strftime("%I:%M %p"))

        # Weather (OpenWeather current weather)
        api_key = "8e44d33930df099337aa531a50e495d0"
        url = (
            f"https://api.openweathermap.org/data/2.5/weather?"
            f"lat={lat}&lon={lng}&appid={api_key}&units=metric"
        )
        json_data = requests.get(url, timeout=15).json()

        # اگر API خطا برگردوند
        if str(json_data.get("cod")) != "200":
            raise ValueError(json_data.get("message", "weather api error"))

        condition = json_data["weather"][0]["main"]
        description = json_data["weather"][0]["description"]
        temp = round(json_data["main"]["temp"])
        pressure = json_data["main"]["pressure"]
        humidity = json_data["main"]["humidity"]
        wind = json_data["wind"]["speed"]

        # به‌روزرسانی UI
        temp_label.config(text=f"{temp} ℃")
        condition_label.config(text=f"{condition} · feels like {temp} ℃")
        wind_label.config(text=str(wind))
        humidity_label.config(text=str(humidity))
        description_label.config(text=description)
        pressure_label.config(text=str(pressure))

    except Exception as error:
        print("ERROR:", error)
        messagebox.showerror("Weather App", "ورودی نامعتبر یا خطای سرویس هواشناسی")


    
#main page
root = tk.Tk()
root.title("Weather App")
root.geometry("900x500+300+200")
root.resizable(False,False)

#search bar
search_img = tk.PhotoImage(file = "search.png")
search_img_label = tk.Label(root, image= search_img)
search_img_label.pack(pady=20,side=tk.TOP)

textfield = tk.Entry(root, justify="center", width=17,
                     font=("roboto",25,"bold"),
                     bg="#3eafe3" , fg="black", border=0)
textfield.place(x=280,y=40)

#search icon
search_icon = tk.PhotoImage(file="search_icon.png")
search_icon_label = tk.Button(root, image = search_icon, border=0,
                                cursor ="hand2", bg="#404040", command=get_weather)
search_icon_label.place(x=590,y=34)     
     
#logo
logo_img=tk.PhotoImage(file="logo.png")      
logo_img_label=tk.Label(root, image=logo_img)
logo_img_label.pack(side=tk.TOP)

#frame
frame_img=tk.PhotoImage(file="box.png")      
frame_img_label=tk.Label(root, image=frame_img)
frame_img_label.pack(pady=10, side=tk.BOTTOM)

#city name
city_label=tk.Label(root, font=("Cambria", 40,"bold"), fg="#e355cd")
city_label.place(x=120 , y=160)

#time
time_label=tk.Label(root, font=("Cambria", 20,"bold"), fg="#4b4bcc")
time_label.place(x=120 , y=220)

#clock
clock_label=tk.Label(root, font=("Helvetica", 20,"bold"), fg="#4b4bcc")
clock_label.place(x=120 , y=260)
  
#labels
label1 = tk.Label(root, text="wind",font =("Helvetica", 15,"bold"),
                fg="white",bg="#1ab5ef")  
label1.place(x=120,y=400)
label2 = tk.Label(root, text="humidity",font =("Helvetica", 15,"bold"),
                fg="white",bg="#1ab5ef")
label2.place(x=280,y=400)
label3 = tk.Label(root, text="description",font =("Helvetica", 15,"bold"),
                fg="white",bg="#1ab5ef")
label3.place(x=450,y=400)
label4 = tk.Label(root, text="pressure",font =("Helvetica", 15,"bold"),
                fg="white",bg="#1ab5ef")
label4.place(x=670,y=400)

temp_label = tk.Label(root, font=("Cambria",70,"bold"),fg="#e355cd")
temp_label.place(x=590,y=170)
condition_label = tk.Label(root, font=("Cambria",15,"bold"), fg="#4b4bcc")
condition_label.place(x=590,y=270)   

wind_label = tk.Label(root, text="...",font =("Helvetica", 20,"bold"),
                fg="#404040",bg="#1ab5ef")
wind_label.place(x=120,y=430)
humidity_label = tk.Label(root, text="...",font =("Helvetica", 20,"bold"),
                fg="#404040",bg="#1ab5ef")
humidity_label.place(x=280,y=430)
description_label = tk.Label(root, text="...",font =("Helvetica", 20,"bold"),
                fg="#404040",bg="#1ab5ef")
description_label.place(x=450,y=430)
pressure_label = tk.Label(root, text="...",font =("Helvetica", 20,"bold"),
                fg="#404040",bg="#1ab5ef") 
pressure_label.place(x=670,y=430) 
             
root.mainloop()

