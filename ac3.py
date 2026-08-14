from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk() 
root.title('Denomination Counter')
root.configure(bg='lightblue')
root.geometry('650x400')

upload = Image.open('denomination.jpg')
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg='lightblue')
label.place(x=180, y=20)

label1 = Label(root, text="Hey User!!! Welcoe to Denomination Application",
               bg='lightblue')
label1.place(relx=0.5, y=340, anchor=CENTER)


def msg():
    MsgBox = messagebox.showinfo(
        "Alert", "Do you want to calculate the denomination count?")
    if MsgBox == 'ok':
        topwin()


button1 = Button(root,
                 text="Let's get Started",
                 command=msg,
                 bg='brown',
                 fg='white',)
button1.place(x=260, y=360)

def topwin():
    top= Toplevel()
    top.title('Denomination calculator')
    top.configure(bg='Grey')
    top.geometry('600x650')


    label = Label(top, text="Enter total amount", bg='Grey')
    entry = Entry(top)
    lb1 = Label(top, text="Here are number of notes for each denomination", bg='ASH GREY')


    l1 = Label(top, text="500", bg=' ASH GREY')
    l2 = Label(top, text="200", bg=' ASH GREY')
    l3 = Label(top, text="100", bg=' ASH GREY')

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
       try:
        global amount
        amount = int(entry.get())
        note500 = amount // 500
        amount %= 500
        note200 = amount // 200 
        amount %= 200
        note100 = amount // 100
        amount %= 100

        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)

        t1.insert(END, str(note500))
        t2.insert(END, str(note200))
        t3.insert(END, str(note100))
       except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a number.")


    btn = Button(top, text="Calculate", command=calculator, bg='brown', fg='white')

    label.place(x=230, y=50)
    entry.place(x=260, y=80)
    btn.place(x=240, y=120)
    lb1.place(x=140, y=170)

    l1.place(x=230, y=200)
    l2.place(x=230, y=240)
    l3.place(x=230, y=280)

    t1.place(x=300, y=200)
    t2.place(x=300, y=240)
    t3.place(x=300, y=280)

    top.mainloop()
root.mainloop()