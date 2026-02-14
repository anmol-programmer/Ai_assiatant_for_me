from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("AI assistant")
root.geometry("500x700")
root.resizable(False, False)
root.config(bg="#D1D7DD")

frame = LabelFrame(root, padx=100, pady=7, borderwidth=3, relief="raised")
frame.config(bg="#091119")
frame.grid(row=0, column=1, padx=55, pady=10)

text_label = Label(frame, text="AI Assistant",
                   font=("Comic Sans MS", 14, "bold"),
                   bg="#091119", fg="white", bd=3)
text_label.grid(row=0, column=0, padx=20, pady=10)

img = ImageTk.PhotoImage(Image.open("image/guiimage.png"))

image_label = Label(frame, image=img, bg="#091119")
image_label.grid(row=1, column=0, pady=50,padx=50)

root.mainloop()
