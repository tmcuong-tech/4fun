from tkinter import *

wd = Tk()
wd.title("Casio Calculator")
wd.resizable(False, False)

# --- Logic functions ---
def btn_click(value):
    current = e.get()
    e.delete(0, END)
    e.insert(0, current + str(value))

def btn_clear():
    e.delete(0, END)

def btn_equal():
    try:
        result = eval(e.get())
        e.delete(0, END)
        e.insert(0, str(result))
    except Exception:
        e.delete(0, END)
        e.insert(0, "Error")

# --- Button style ---
BTN_STYLE = dict(width=6, height=2, font="Arial 20 bold", relief=RAISED, bd=4)
NUM_COLOR  = dict(bg="#f0f0f0", activebackground="#dcdcdc")
OP_COLOR   = dict(bg="#f5a623", fg="white", activebackground="#e0941a")
EQ_COLOR   = dict(bg="#4CAF50", fg="white", activebackground="#43a047")
CLR_COLOR  = dict(bg="#e74c3c", fg="white", activebackground="#c0392b")

# --- Buttons ---
bt_7     = Button(text='7', command=lambda: btn_click('7'), **BTN_STYLE, **NUM_COLOR)
bt_8     = Button(text='8', command=lambda: btn_click('8'), **BTN_STYLE, **NUM_COLOR)
bt_9     = Button(text='9', command=lambda: btn_click('9'), **BTN_STYLE, **NUM_COLOR)
bt_div   = Button(text='÷', command=lambda: btn_click('/'), **BTN_STYLE, **OP_COLOR)
bt_4     = Button(text='4', command=lambda: btn_click('4'), **BTN_STYLE, **NUM_COLOR)
bt_5     = Button(text='5', command=lambda: btn_click('5'), **BTN_STYLE, **NUM_COLOR)
bt_6     = Button(text='6', command=lambda: btn_click('6'), **BTN_STYLE, **NUM_COLOR)
bt_mul   = Button(text='×', command=lambda: btn_click('*'), **BTN_STYLE, **OP_COLOR)
bt_1     = Button(text='1', command=lambda: btn_click('1'), **BTN_STYLE, **NUM_COLOR)
bt_2     = Button(text='2', command=lambda: btn_click('2'), **BTN_STYLE, **NUM_COLOR)
bt_3     = Button(text='3', command=lambda: btn_click('3'), **BTN_STYLE, **NUM_COLOR)
bt_sub   = Button(text='−', command=lambda: btn_click('-'), **BTN_STYLE, **OP_COLOR)
bt_clear = Button(text='C',  command=btn_clear,              **BTN_STYLE, **CLR_COLOR)
bt_0     = Button(text='0',  command=lambda: btn_click('0'), **BTN_STYLE, **NUM_COLOR)
bt_eq    = Button(text='=',  command=btn_equal,              **BTN_STYLE, **EQ_COLOR)
bt_add   = Button(text='+',  command=lambda: btn_click('+'), **BTN_STYLE, **OP_COLOR)

# --- Entry display ---
e = Entry(width=14, borderwidth=6, font="Arial 28 bold",
          justify=RIGHT, bg="#1e1e2e", fg="#cdd6f4",
          insertbackground="white", relief=FLAT)
e.grid(row=0, column=0, columnspan=4, padx=15, pady=15, ipady=12)

# --- Layout ---
PAD = dict(padx=6, pady=6)
bt_7.grid(row=1, column=0, **PAD)
bt_8.grid(row=1, column=1, **PAD)
bt_9.grid(row=1, column=2, **PAD)
bt_div.grid(row=1, column=3, **PAD)

bt_4.grid(row=2, column=0, **PAD)
bt_5.grid(row=2, column=1, **PAD)
bt_6.grid(row=2, column=2, **PAD)
bt_mul.grid(row=2, column=3, **PAD)

bt_1.grid(row=3, column=0, **PAD)
bt_2.grid(row=3, column=1, **PAD)
bt_3.grid(row=3, column=2, **PAD)
bt_sub.grid(row=3, column=3, **PAD)

bt_clear.grid(row=4, column=0, **PAD)
bt_0.grid(row=4, column=1, **PAD)
bt_eq.grid(row=4, column=2, **PAD)
bt_add.grid(row=4, column=3, **PAD)

# --- Center window on screen ---
wd.update_idletasks()
w = wd.winfo_width()
h = wd.winfo_height()
sw = wd.winfo_screenwidth()
sh = wd.winfo_screenheight()
x = (sw - w) // 2
y = (sh - h) // 2
wd.geometry(f"{w}x{h}+{x}+{y}")

wd.mainloop()