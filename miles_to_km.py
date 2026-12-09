from tkinter import *

def mile_km_convert():
    miles = float(input.get())
    km = round(miles * 1.609344, 3)
    label3.config(text=f"{km}")

window = Tk()
window.title("Miles to KM converter")
window.config(padx=10, pady=10)

input = Entry(width=10)
input.grid(column=1, row=0)

label1 = Label(text="Miles")
label1.grid(column=2, row=0)

label2 = Label(text="is equal to")
label2.grid(column=0, row=1)

label3 = Label(text="0")
label3.grid(column=1, row=1)

label4 = Label(text="Km")
label4.grid(column=2, row=1)

button = Button(text="Calcualte", command=mile_km_convert)
button.grid(column=1, row=2)

window.mainloop()