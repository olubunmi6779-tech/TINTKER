from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title('My Photo Album')
window.geometry('400x420')

title = Label(window, text='My Photo Album', fg='white', bg='purple', width=40)
title.pack(pady=20)
img_file = Image.open('profile.jpg')
img_file = img_file.resize((300, 180))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window, image=photo)
pic.pack(pady=20)

def show_message():
    messagebox.showinfo('Grat !!', 'You clicked on a photo!')
msg_btn = Button(window, text='Click to React', bg='blue', fg='white', command=show_message)
msg_btn.pack(pady=5)

def show_details():
    top = Toplevel()
    top.title('Photo Details')
    top.geometry('300x200')
    info = Label(top, text='A beauiful image of a singer')
    info.pack(pady=10)
    place = Label(top, text='Place: New York')
    place.pack()
    top.mainloop()
details_btn = Button(window, text='Show Details', bg='green', fg='white', command=show_details)
details_btn.pack(pady=5)


window.mainloop()