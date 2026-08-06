import tkinter as tk

# Create window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# Entry box
entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

expression = ""

# Functions
def press(value):
    global expression
    expression += str(value)
    entry.delete(0, tk.END)
    entry.insert(0, expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(0, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        expression = ""

def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

# Buttons
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
    ("C",5,0)
]

for (text, row, col) in buttons:
    if text == "=":
        cmd = equal
    elif text == "C":
        cmd = clear
    else:
        cmd = lambda x=text: press(x)

    tk.Button(
        root,
        text=text,
        width=6,
        height=2,
        font=("Arial", 16),
        command=cmd
    ).grid(row=row, column=col, padx=5, pady=5)

root.mainloop()