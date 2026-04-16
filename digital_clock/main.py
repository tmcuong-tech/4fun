import tkinter as tk
import time

window = tk.Tk()
window.title('đồng hồ điện tử')
window.geometry('800x200')
window.resizable(True, True)

label = tk.Label(window, bg='white', fg='black', font=('DJB Get Digital', 150))
label.pack(expand=True, fill='both')


def update_clock() -> None:
    tgian = time.strftime('%H:%M:%S')
    label.config(text=tgian)
    window.after(1000, update_clock)


update_clock()
window.mainloop()