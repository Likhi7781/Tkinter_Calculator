import tkinter as tk
'''imports tkinter module as tk , tk is alias name for easy access'''
#button click handler
def press(v):
    entry.insert(tk.END,v) #called when a number opertaor button is clicked, inserts the pressed value at the end of the entry widget
def clear():
    entry.delete(0,tk.END) #clears the calculator screen, delete's all the characters from index 0-end
def backspace():
    text=entry.get()
    if text:
        entry.delete(len(text)-1)
#calculator function
def calc():
    try:
        result = eval(entry.get()) #entry.get() retrives the expression e.g-(2+6)--eval() evaluates the string as a python expression
        entry.delete(0,tk.END) #clears the old expression
        entry.insert(0,result) #Displays exception instead of crashing
    except:
        entry.delete(0,tk.End) #clears the invalid exp eg-5++
        entry.insert(0,"Invalid expression") #displays error message without crashing


#------------------------------------------------------
#main window creation
root=tk.Tk() #creates the main window
root.title("calculator") #sets title
root.configure(bg="#1e1e1e") #sets bg color
root.resizable(False,False) #window cannot be resized , it will be of fixed size!
entry=tk.Entry(
    root,
    font=("poppins", 20),
    bg="black",
    fg="white",
    bd=1,
    justify="right",
)
#text input feild , acts as calculator display, right- aligned for better calculator look!

entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
#buttons labels
buttons =[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+",
    ]
#represent calculator buttons stored in list to reduce repetetive code
#dynamic button creation
r=1
c=0
#rows and cols counter for grid layout
for b in buttons:
    cmd=calc if b=="=" else lambda x=b: press(x) #if button is = , call calc else call press with button value , lambda x=b prevents late binding issues
    tk.Button(
        root,
        text=b,
        command=cmd, #these 3 lines create a button
        font=("calibri",14),
        width=5,
        height=2,
        bg="orange" if b in "+-*/" else "black",
        fg="white",
        bd=1,

    ).grid(row=r, column=c,padx=6,pady=6)
    c+=1
    if c==4:
        r+=1
        c=0 #moves to next row after 4 buttons
#clear button
tk.Button(
    root,
    text="Clear",
    command=clear,
    font=("calibri",14),
    width=5,
    height=2,
    bg="orange",
    fg="white",
    bd=1,


).grid(row=r, column=0, columnspan=3,padx=4, pady=4) #clears the screen
tk.Button(
    root,
    text="backspace",
    command=backspace,
    font=("calibri",14),
    width=8,
    height=2,
    bg="orange",
    fg="white",
    bd=1,


).grid(row=r, column=1, columnspan=9,padx=4, pady=4)
root.mainloop() #event loop keeps the window running, llistens to user interactions
