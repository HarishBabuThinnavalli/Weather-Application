from tkinter import *
from tkinter import ttk
import requests

# Function to get data from API :
def data_get():
    city=city_name.get()
    data = requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=d16d213bfb6d9efa0662195a830f371f").json()
    w_label1.config(text=data['weather'][0]['main'])
    wb_label1.config(text=data["weather"][0]["description"])
    temp_label1.config(text=str(int(data["main"]["temp"]-273.15))+"°C")
    per_label1.config(text=str(data["main"]["pressure"])+' hPa')
    hum_label1.config(text=str(int(data["main"]["humidity"]))+"%")
    print(data)

window=Tk()
window.title("Weather App")
window.geometry("500x500")
window.configure(bg="#FFF9F0")

#Title :
name_label=Label(window,text="Weather App",font=("Times New Roman",30,"bold"), padx=10, pady=10, bg="#FF8C42", fg="#432818")
name_label.place(x=30,y=50,height=50,width=440)
list_state_name=["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand",
    "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"]

#Combobox :
city_name=StringVar()
com=ttk.Combobox(window,text="Select City", values=list_state_name, font=("Times New Roman",20,"bold"),textvariable=city_name)
com.place(x=45,y=125,height=45,width=410)

#Button :
done_button=Button(window,text="Get Weather",font=("Times New Roman",18,"bold"), bg="#F25F5C", fg="#432818",command=data_get)
done_button.place(x=170,y=190,height=40,width=170)

#Weather details :
w_label=Label(window,text="Weather climate",font=("Times New Roman",16), fg="#432818")
w_label.place(x=30,y=260,height=30,width=200)
w_label1=Label(window,text="WC",font=("Times New Roman",16), fg="#432818") 
w_label1.place(x=265,y=260,height=30,width=200)

#Weather description :
wb_label=Label(window,text="Weather description",font=("Times New Roman",16), fg="#432818")
wb_label.place(x=30,y=300,height=30,width=200)
wb_label1=Label(window,text="Wd",font=("Times New Roman",16), fg="#432818")
wb_label1.place(x=265,y=300,height=30,width=200)

#Temperature :
temp_label=Label(window,text="Temperature",font=("Times New Roman",16), fg="#432818")
temp_label.place(x=30,y=340,height=30,width=200)
temp_label1=Label(window,text="Tpt",font=("Times New Roman",16), fg="#432818")
temp_label1.place(x=265,y=340,height=30,width=200)

#Pressure :
per_label=Label(window,text="Pressure",font=("Times New Roman",16), fg="#432818")
per_label.place(x=30,y=380,height=30,width=200)
per_label1=Label(window,text="Press",font=("Times New Roman",16), fg="#432818")
per_label1.place(x=265,y=380,height=30,width=200)

#Humidity :
hum_label=Label(window,text="Humidity",font=("Times New Roman",16), fg="#432818")
hum_label.place(x=30,y=420,height=30,width=200)
hum_label1=Label(window,text="Hmd",font=("Times New Roman",16), fg="#432818")
hum_label1.place(x=265,y=420,height=30,width=200)

window.mainloop()