import tkinter as tk
from PIL import Image, ImageTk

zakysoncheke = 0

def on_click():
    global zakysoncheke
    zakysoncheke += 1
    print("mops zdes")
    counter_label.config(text=f"Закусонов съедено: {zakysoncheke}")

app = tk.Tk()
app.title = ("Zakysone")
app.geometry = ("1280x720")

img = Image.open("images.png")
pic = ImageTk.PhotoImage(img)
btn = tk.Button(app, text="zakusone", command= on_click)
btn.pack()

counter_label = tk.Label(app, text="Закусонов съедено: 0", font=("Arial", 14))
counter_label.pack()

tk.Label(app, image=pic).pack()
app.mainloop()
