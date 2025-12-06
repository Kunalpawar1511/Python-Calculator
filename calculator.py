import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("310x380")
root.resizable(False, False)

equation = ""

def show(value):
    global equation
    equation += value
    label_result.config(text=equation)

def clear():
    global equation
    equation = ""
    label_result.config(text=equation)

def calculate():
    global equation
    try:
        result = str(eval(equation))
        label_result.config(text=result)
        equation = result
    except:
        label_result.config(text="Error")
        equation = ""

label_result = tk.Label(root, width=25, height=2, text="", anchor="e", font=("Arial", 24))
label_result.pack(pady=10)

buttons = [
    ("7", 10, 100), ("8", 90, 100), ("9", 170, 100), ("/", 250, 100),
    ("4", 10, 160), ("5", 90, 160), ("6", 170, 160), ("*", 250, 160),
    ("1", 10, 220), ("2", 90, 220), ("3", 170, 220), ("-", 250, 220),
    ("0", 10, 280), (".", 90, 280), ("=", 170, 280), ("+", 250, 280),
]

for (text, x, y) in buttons:
    if text == "=":
        tk.Button(root, text=text, command=calculate, width=5, height=2).place(x=x, y=y)
    else:
        tk.Button(root, text=text, command=lambda v=text: show(v), width=5, height=2).place(x=x, y=y)

tk.Button(root, text="C", command=clear, width=22, height=2).place(x=10, y=330)

root.mainloop()
