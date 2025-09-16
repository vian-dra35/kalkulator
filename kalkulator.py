import tkinter as tk
from tkinter import messagebox

# Fungsi evaluasi ekspresi kompleks
def evaluate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception as e:
        messagebox.showerror("ERROR", f"Invalid expression\n{e}")

# Fungsi untuk menambahkan karakter ke input
def add_to_expression(value):
    entry.insert(tk.END, value)

# Fungsi untuk menghapus input
def clear():
    entry.delete(0, tk.END)

# Setup GUI
root = tk.Tk()
root.title("Kalkulator Kompleks")
root.geometry("300x400")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, padx=10, pady=10)

# Tombol kalkulator
buttons = [
    ['7', '8', '9', '+'],
    ['4', '5', '6', '-'],
    ['1', '2', '3', '*'],
    ['0', 'j', '.', '/'],
    ['(', ')', 'c', '=']
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill='both')
    for btn in row:
        if btn == '=':
            action = evaluate
        elif btn == 'c':
            action = clear
        else:
            action = lambda x=btn: add_to_expression(x)
        
        b = tk.Button(row_frame, text=btn, font=("Arial", 18), command=action)
        b.pack(side='left', expand=True, fill='both', padx=2, pady=2)

root.mainloop()
