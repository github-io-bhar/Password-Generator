
"""Created by Abhyudaya Swarnim Bhargav"""

import random
from tkinter import *
from tkinter import ttk as tk
from PIL import ImageTk, Image

root = Tk()
logo = ImageTk.PhotoImage(Image.open("logo.png"))
root.iconphoto(False, logo)
root.minsize(800, 700)
root.maxsize(800, 700)
root.title("Password Generator")
root.configure(bg="magenta")

lbl = Label(root, width=8000, height=2, bg="magenta")
image = Image.open('logo.png')
my_img=image.resize((64, 64))
img=ImageTk.PhotoImage(my_img)
style = tk.Style()
style.configure("TScale", background="magenta")
alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
ALPHA = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
special = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '~', '`']
num = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']

def check() :
    global slider
    global lbl
    counter = 0
    acheck = False
    Acheck = False
    scheck = False
    ncheck = False
    lcheck = False
    password = inputpassname.get()
    length = len(password)
    if (length >= 8) :
        lcheck = True
    if (password == "") :
        label1['text'] = "Input box is empty"
        label2['text'] = ""
        label3['text'] = ""
        slider['value'] = 0
        lbl.place(relx=0.5, rely=0.69, anchor=CENTER)
    else :
        for i in password :
            if i in alpha :
                acheck = True
            if i in ALPHA :
                Acheck = True
            if i in special :
                scheck = True
            if i in num :
                ncheck = True
        if (lcheck == True) :
            counter += 2
        if (acheck == True) :
            counter += 2
        if (Acheck == True) :
            counter += 2
        if (scheck == True) :
            counter += 2
        if (ncheck == True) :
            counter += 2
        slider['value'] = counter
        label2['text'] = counter
        if(counter == 10) :
            label3['text'] = "Your password strength is the best"
        elif (counter < 6) :
            label3['text'] = "Your password strength is not good"
        else :
            label3['text'] = "Your password strength is good"
        label1['text'] = "Your Password Strength:"
        lbl.place_forget()
def generate() :
    global lbl
    password = inputpassname.get()
    length = len(password)
    if (password == "") :
        global lbl
        label1['text'] = "Input box is empty"
        label2['text'] = ""
        label3['text'] = ""
        slider['value'] = 0
        lbl.place(relx=0.5, rely=0.69, anchor=CENTER)
    else :
        mainword = ""
        if (length < 4) :
            remain = 4 - length
            mainwordlen = len(mainword)
            while (mainwordlen < remain) :
                randomarray = [alpha, special, num]
                randomno = random.randint(0, 2)
                result = randomarray[randomno]
                lengthresult = len(result)
                randomno1 = random.randint(0, lengthresult-1)
                mainword += result[randomno1]
                mainwordlen +=1
        else :
            cnt = 0
            for word in password :
                cnt += 1
                mainword += word
                if(cnt == 4) :
                    break
        total = ""
        al1 = alpha[random.randint(0, 25)]
        al2 = alpha[random.randint(0, 25)]
        AL1 = ALPHA[random.randint(0, 25)]
        AL2 = ALPHA[random.randint(0, 25)]
        sp1 = special[random.randint(0, 11)]
        sp2 = special[random.randint(0, 11)]
        nu1 = num[random.randint(0, 9)]
        nu2 = num[random.randint(0, 9)]
        randomno2 = random.randint(1, 3)
        if (randomno2 == 1) :
            total = mainword + al1 + sp2 + AL1 + nu2 + sp1 + al2 + nu1 + AL2
        elif (randomno2 == 2) :
            total = al1 + AL1 + sp1 + nu1 + mainword + al2 + AL2 + sp2 + nu2
        else :
            total = al1 + sp2 + AL1 + nu2 + sp1 + al2 + nu1 + AL2 + mainword
        inputpassname.delete(0, END)
        inputpassname.insert(END, total)
        label1['text'] = "Password Generated"
        label2['text'] = ""
        label3['text'] = ""
        slider['value'] = 0
        lbl.place(relx=0.5, rely=0.69, anchor=CENTER)

logolabel = Label(root, image=img, bg="magenta")
logolabel.place(relx=0.5, rely=0.05, anchor=CENTER)
label = Label(root, font=("Cooper Black", 35, "underline"), text="Password Generator", bg="magenta")
label.place(relx=0.5, rely=0.14, anchor=CENTER)
labelpassname = Label(root, text="Enter the password you use or any letter:", bg="magenta", font=("Arial Black", 15))
labelpassname.place(relx=0.5, rely=0.29, anchor=CENTER)
inputpassname = Entry(root, font=("Constantia", 15))
inputpassname.place(relx=0.5, rely=0.39, anchor=CENTER)
checkbtn = Button(root, text="Check Password Strength", command=check, bg="orange", font=("Forte", 15))
checkbtn.place(relx=0.5, rely=0.49, anchor=CENTER)
label1 = Label(root, text="", font=("Elephant", 15), bg="magenta")
label1.place(relx=0.5, rely=0.59, anchor=CENTER)
slider = tk.Scale(root, from_=0, to=10, orient="horizontal", style="TScale", length=700)
slider.place(relx=0.5, rely=0.64, anchor=CENTER)
lbl = Label(root, width=8000, height=2, bg="magenta")
lbl.place(relx=0.5, rely=0.64, anchor=CENTER)
label2 = Label(root, text="", bg="magenta", font=("Arial Black", 20))
label2.place(relx=0.5, rely=0.69, anchor=CENTER)
label3 = Label(root, text="", bg="magenta", font=("Bahnschrift", 15))
label3.place(relx=0.5, rely=0.74, anchor=CENTER)
genbtn = Button(root, text="Generate Password", command=generate, bg="orange", font=("Forte", 15))
genbtn.place(relx=0.5, rely=0.84, anchor=CENTER)
label4 = Label(root, text="Created By: Abhyudaya Swarnim Bhargav VIII-H", bg="magenta", font=("MV Boli", 20))
label4.place(relx=0.5, rely=0.93, anchor=CENTER)


root.mainloop()