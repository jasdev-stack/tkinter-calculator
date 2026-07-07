import tkinter
import re
root = tkinter.Tk()
root.geometry("360x550")
root.title("Calculator")
root.resizable(False, False)
root.configure(bg="#202124")

display = tkinter.Entry(root, font=('Segoe UI', 40, "bold"), justify='right', state='readonly', bd=0, relief="flat", readonlybackground="#202124", fg="#FFFFFF")
display.pack(padx=15, pady=(20, 15), fill='x')

is_answered = False

def clear():
    display.config(state="normal")
    display.delete(0, tkinter.END)
    display.config(state='readonly')

def append(value):
    global is_answered
    if value in "0123456789" :
        if is_answered == True:
            clear()
            display.config(state='normal')
            display.insert(tkinter.END, value)
            is_answered = False
        else:
            display.config(state='normal')
            display.insert(tkinter.END, value)
            is_answered = False
    elif value in "+-×÷%":
        text = display.get()
        if len(text) == 0:
            return
        if text[-1] in "+-×÷%":
                return 
        display.config(state='normal')
        display.insert(tkinter.END, value)
    elif value=='.' :
        checkInput = display.get()
        if len(checkInput) == 0:
            display.config(state='normal')
            display.insert(tkinter.END, '0.')
        
        elif checkInput[-1] in "+-×÷%":
            display.config(state='normal')
            display.insert(tkinter.END, '0.')
        
        else:
            parts = re.split(r"[+\-×÷%]", checkInput)

            if "." in parts[-1]:
                return
            
            display.config(state='normal')
            display.insert(tkinter.END, ".")
     

    display.config(state='readonly')



def update_display(value):
    clear()
    display.config(state='normal')
    display.insert(tkinter.END, value)
    display.config(state='readonly')

def equal():
    get_value = display.get()
    get_value = get_value.replace("×", "*").replace("÷", "/")
    global is_answered
    try:
        result = eval(get_value)
        update_display(result)
        is_answered = True
    except ZeroDivisionError:
        update_display("Cannot Divide by Zero")
        is_answered = True
    except SyntaxError:
        update_display("Syntax Error")
        is_answered = True



def backspace():
    display.config(state='normal')
    if display.get() != "":
        last_index = len(display.get()) - 1
        display.delete(last_index)
    display.config(state="readonly")



buttonframe = tkinter.Frame(root)
buttonframe.columnconfigure(0, weight=1)
buttonframe.columnconfigure(1, weight=1)
buttonframe.columnconfigure(2, weight=1)
buttonframe.columnconfigure(3, weight=1)
buttonframe.configure(bg="#202124")

for i in range(5):
    buttonframe.rowconfigure(i, weight=1)

btn7 = tkinter.Button(buttonframe, text='7',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("7"), height=2)
btn7.grid(row=1, column=0, sticky="nsew", padx=3, pady=3)

btn8 = tkinter.Button(buttonframe, text='8',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("8"), height=2)
btn8.grid(row=1, column=1, sticky="nsew", padx=3, pady=3)

btn9 = tkinter.Button(buttonframe, text='9',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("9"), height=2)
btn9.grid(row=1, column=2, sticky="nsew", padx=3, pady=3)

btndiv = tkinter.Button(buttonframe, text='÷',font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("÷"), height=2)
btndiv.grid(row=1, column=3, sticky="nsew", padx=3, pady=3)

btn4 = tkinter.Button(buttonframe, text='4',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("4"), height=2)
btn4.grid(row=2, column=0, sticky="nsew", padx=3, pady=3)

btn5 = tkinter.Button(buttonframe, text='5',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("5"), height=2)
btn5.grid(row=2, column=1, sticky="nsew", padx=3, pady=3)

btn6 = tkinter.Button(buttonframe, text='6',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("6"), height=2)
btn6.grid(row=2, column=2, sticky="nsew", padx=3, pady=3)

btnmul = tkinter.Button(buttonframe, text='×',font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("×"), height=2)
btnmul.grid(row=2, column=3, sticky="nsew", padx=3, pady=3)

btn1 = tkinter.Button(buttonframe, text='1',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("1"), height=2)
btn1.grid(row=3, column=0, sticky="nsew", padx=3, pady=3)

btn2 = tkinter.Button(buttonframe, text='2',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("2"), height=2)
btn2.grid(row=3, column=1, sticky="nsew", padx=3, pady=3)

btn3 = tkinter.Button(buttonframe, text='3',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("3"), height=2)
btn3.grid(row=3, column=2, sticky="nsew", padx=3, pady=3)

btnsub = tkinter.Button(buttonframe, text='-',font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("-"), height=2)
btnsub.grid(row=3, column=3, sticky="nsew", padx=3, pady=3)

btn0 = tkinter.Button(buttonframe, text='0',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("0"), height=2)
btn0.grid(row=4, column=0, sticky="nsew", padx=3, pady=3)

btndot = tkinter.Button(buttonframe, text='.',font=('Arial', 18),bg="#3E3D3D", activebackground="#2E2C2C", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("."), height=2)
btndot.grid(row=4, column=1, sticky="nsew", padx=3, pady=3)

btnequ = tkinter.Button(buttonframe, text='=',font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=equal, height=2)
btnequ.grid(row=4, column=2, sticky="nsew", padx=3, pady=3)

btnadd = tkinter.Button(buttonframe, text='+',font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("+"), height=2)
btnadd.grid(row=4, column=3, sticky="nsew", padx=3, pady=3)

clearbutton = tkinter.Button(buttonframe, text="Clear", font=("Arial", 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=clear, height=2)
clearbutton.grid(row=0, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)

btnmod = tkinter.Button(buttonframe, text='%', font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=lambda: append("%"), height=2)
btnmod.grid(row=0, column=2, sticky="nsew", padx=3, pady=3)

delbutton = tkinter.Button(buttonframe, text='⌫', font=('Arial', 18),bg="#2E2C2C", activebackground="#3E3D3D", fg="#FFFFFF", relief="flat", bd=0, command=backspace, height=2)
delbutton.grid(row=0, column=3, sticky="nsew", padx=3, pady=3)


buttonframe.pack(fill='x', pady=(20, 0))

root.mainloop()




