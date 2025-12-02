# -*- coding: utf-8 -*-
import tkinter as tk
from arabic_reshaper import reshape
from bidi.algorithm import get_display

def rtl(text):
    # Reshape Arabic/Persian letters and compute RTL visual order
    return get_display(reshape(text))

root = tk.Tk()
root.title("برنامه ساده")

# Choose a font that supports Persian
FONT_NAME = "Vazirmatn"  # Try "Tahoma" or "Segoe UI" on Windows if Vazir not installed

label = tk.Label(root,
                 text=rtl("سلام! این یک برنامه ساده است."),
                 font=(FONT_NAME, 14),
                 anchor="e",
                 justify="right")
label.pack(fill="x", padx=12, pady=10)

def on_click():
    label.config(text=rtl("دکمه را زدی! خوش آمدی."))

button = tk.Button(root,
                   text=rtl("کلیک کن"),
                   font=(FONT_NAME, 12),
                   command=on_click)
button.pack(padx=12, pady=10, anchor="e")

root.mainloop()
