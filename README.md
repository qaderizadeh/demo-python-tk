# demo-python-tk

A demo project showcasing how to run a **Python Tkinter GUI app** inside a **Debian XFCE container** with **VNC/NoVNC access**, overcoming common restrictions of Tkinter on Linux.  
It also demonstrates proper rendering of **Arabic/Persian text** using the Vazirmatn font, `arabic-reshaper`, and `bidi`.

---

## 🚀 Features
- Run Tkinter apps in a headless Linux container
- Access GUI via VNC and browser-based NoVNC
- Support for Arabic/Persian text rendering
- Includes example `app.py` and setup instructions

---

## 📦 Dependencies

Install the following packages inside your Debian container:

```bash
sudo apt update
sudo apt install -y \
  fonts-vazirmatn \
  python3-tk \
  python3-arabic-reshaper \
  python3-bidi
