"""import random


target= random.randint(1, 100)
while True:
    userChoice = int(input("Guess the target OR Quit(Q): "))
    if (userChoice == "Q"):
        break
    
    userChoice= int(userChoice)
    if(userChoice == target):
        print("correct guess  : You win !!")
        break 

    if(userChoice < target):
        print("your number is too small please guess bigger between (1 to 100) again.....👊")
    elif(userChoice > target):
        print("your number is bigger than target plss guess less again😁")


print("~~~~~~~GAME OVER~~~~~~~~~~")"""



"""calculator"""


from tkinter import *

# ---------- Functions ----------
def click(value):
    display.insert(END, value)

def clear():
    display.delete(0, END)

def equal():
    try:
        result = eval(display.get())
        display.delete(0, END)
        display.insert(END, result)
    except:
        display.delete(0, END)
        display.insert(END, "Error")

# ---------- Window ----------
root = Tk()
root.title("Calculator")
root.geometry("300x400")

# ---------- Display ----------
display = Entry(root, font=("Arial", 20), borderwidth=5, relief=RIDGE, justify="right")
display.pack(fill=X, padx=10, pady=10)

# ---------- Buttons ----------
frame = Frame(root)
frame.pack()

buttons = [
    ("7",0,0), ("8",0,1), ("9",0,2), ("+",0,3),
    ("4",1,0), ("5",1,1), ("6",1,2), ("-",1,3),
    ("1",2,0), ("2",2,1), ("3",2,2), ("*",2,3),
    ("C",3,0), ("0",3,1), ("=",3,2), ("/",3,3)
]

for text, row, col in buttons:
    if text == "=":
        Button(frame, text=text, width=5, height=2, command=equal).grid(row=row, column=col)
    elif text == "C":
        Button(frame, text=text, width=5, height=2, command=clear).grid(row=row, column=col)
    else:
        Button(frame, text=text, width=5, height=2,
               command=lambda t=text: click(t)).grid(row=row, column=col)

# ---------- Main Loop ----------
root.mainloop()
    