import tkinter as tk
from PIL import Image, ImageTk

app = tk.Tk()
app.title = ("Zakysone")
app.geometry = ("1280x720")

img = Image.open("images.png")
pic = ImageTk.PhotoImage(img)

tk.Label(app, image=pic).pack()
app.mainloop()
