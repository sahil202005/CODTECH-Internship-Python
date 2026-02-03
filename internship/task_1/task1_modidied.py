from tkinter import *
import requests
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk

# 🔑 Put your OpenWeatherMap API key here
API_KEY = "830bea66320a5884dab1cdeac2a9edce"

# ---------------- WEATHER FUNCTION ---------------- #
def show_weather():
    city = city_var.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    if "weather" in data and "main" in data:
        # ---- Weather values ----
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]

        # ---- WEATHER ID (ICON LOGIC) ----
        weather_id = data["weather"][0]["id"]

        if 200 <= weather_id <= 531:           # Thunderstorm / Rain / Drizzle
            icon_label.config(image=rain_icon)
            icon_label.image = rain_icon

        elif 600 <= weather_id <= 622:         # Snow
            icon_label.config(image=cold_icon)
            icon_label.image = cold_icon

        elif 701 <= weather_id <= 781:         # Fog / Mist / Haze
            icon_label.config(image=cold_icon)
            icon_label.image = cold_icon

        elif weather_id == 800:                # Clear sky
            icon_label.config(image=sun_icon)
            icon_label.image = sun_icon

        elif 801 <= weather_id <= 804:         # Clouds
            icon_label.config(image=rain_icon)
            icon_label.image = rain_icon

        # ---- GRAPH ----
        ax.clear()
        ax.set_facecolor("none")  # keep transparent

        ax.bar(
            ["Temp (°C)", "Humidity (%)", "Pressure (hPa)", "Wind (m/s)"],
            [temp, humidity, pressure, wind]
        )

        ax.set_title(f"Weather Data - {city}")
        canvas.draw()

# ---------------- GUI SETUP ---------------- #
window = Tk()
window.title("Weather App")
window.geometry("800x600")

# ---- Background Image ----
bg_image = PhotoImage(file="background1.png")
Label(window, image=bg_image).place(x=0, y=0, relwidth=1, relheight=1)



# ---- Resize icons properly ----
sun_img = Image.open("sun.png").resize((32, 32), Image.LANCZOS)
rain_img = Image.open("rain.png").resize((32, 32), Image.LANCZOS)
cold_img = Image.open("cold.png").resize((32, 32), Image.LANCZOS)

sun_icon = ImageTk.PhotoImage(sun_img)
rain_icon = ImageTk.PhotoImage(rain_img)
cold_icon = ImageTk.PhotoImage(cold_img)

# ---- Icon label (NO bg color) ----
icon_label = Label(window, bd=0)
icon_label.place(x=750, y=10)


# ---- Controls Frame ----
control_frame = Frame(window, bg="white")
control_frame.place(x=200, y=20)

Label(control_frame, text="Select City:", bg="white").grid(row=0, column=0, padx=5)

cities = [
    "Mumbai","Pune","Nagpur","Nashik",
    "Delhi",
    "Bengaluru","Mysuru","Mangaluru",
    "Chennai","Coimbatore","Madurai",
    "Hyderabad","Warangal",
    "Visakhapatnam","Vijayawada",
    "Kolkata","Durgapur","Siliguri",
    "Ahmedabad","Surat","Vadodara","Rajkot",
    "Jaipur","Udaipur","Jodhpur",
    "Lucknow","Kanpur","Varanasi","Noida",
    "Bhopal","Indore","Gwalior",
    "Patna","Gaya",
    "Chandigarh","Ludhiana","Amritsar",
    "Gurugram","Faridabad",
    "Thiruvananthapuram","Kochi","Kozhikode",
    "Bhubaneswar","Cuttack",
    "Guwahati","Ranchi","Raipur",
    "Shimla","Dehradun",
    "Srinagar","Jammu",
    "Panaji"
]

city_var = StringVar(value=cities[0])
OptionMenu(control_frame, city_var, *cities).grid(row=0, column=1, padx=5)

Button(
    control_frame,
    text="Show Weather",
    command=show_weather,
    padx=10,
    pady=5
).grid(row=0, column=2, padx=10)

# ---- Graph Frame ----
graph_frame = Frame(window, bg="white")
graph_frame.place(x=50, y=80, width=700, height=480)

# ---- Matplotlib Figure (TRANSPARENT) ----
fig = Figure(figsize=(6, 4), dpi=100)
fig.patch.set_alpha(0)        # transparent figure

ax = fig.add_subplot(111)
ax.set_facecolor("none")      # transparent plot area

canvas = FigureCanvasTkAgg(fig, master=graph_frame)
canvas.get_tk_widget().pack(fill=BOTH, expand=True)

window.mainloop()
