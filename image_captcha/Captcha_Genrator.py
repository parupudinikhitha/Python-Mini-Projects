"""
Instructions
1. Install captcha: pip install captcha
2. download fonts and update the path in code
3. run the code
"""
from io import BytesIO
from tkinter import *
from random import randint
from tkinter import messagebox
from captcha.image import ImageCaptcha
image = ImageCaptcha()   
captcha_text = str(randint(100000, 999999))
image.write(captcha_text, "out.png")
def verify():
    global captcha_text
    user_input = t1.get("1.0", END).strip()
    if user_input == captcha_text:
        messagebox.showinfo("Success", "Verified")
    else:
        messagebox.showinfo("Alert", "Not Verified")
        refresh()
def refresh():
    global captcha_text, photo
    captcha_text = str(randint(100000, 999999))
    image.write(captcha_text, "out.png")
    photo = PhotoImage(file="out.png")
    l1.config(image=photo)
    l1.image = photo   
root = Tk()
root.title("Image Captcha")
photo = PhotoImage(file="out.png")
l1 = Label(root, image=photo)
l1.image = photo
l1.pack(pady=10)
t1 = Text(root, height=2, width=20, font=("Arial", 14))
t1.pack(pady=5)
Button(root, text="Submit", command=verify).pack(pady=5)
Button(root, text="Refresh", command=refresh).pack(pady=5)
root.mainloop()
