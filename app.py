import tkinter as tk
from tkinter import messagebox
import pyttsx3


# ---------------- SPEAK FUNCTION ----------------
def speak():
    text = text_box.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    try:
        # Create a new engine every time
        engine = pyttsx3.init()

        # Set speaking speed
        engine.setProperty("rate", 160)

        # Set volume (0.0 to 1.0)
        engine.setProperty("volume", 1.0)

        engine.say(text)
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- CLEAR FUNCTION ----------------
def clear_text():
    text_box.delete("1.0", tk.END)


# ---------------- EXIT FUNCTION ----------------
def exit_app():
    root.destroy()


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Text To Speech Converter")
root.geometry("600x420")
root.resizable(False, False)

# ---------------- HEADING ----------------
heading = tk.Label(
    root,
    text="Text To Speech Converter",
    font=("Arial", 22, "bold")
)

heading.pack(pady=15)

# ---------------- TEXT BOX ----------------
text_box = tk.Text(
    root,
    height=10,
    width=60,
    font=("Arial", 12)
)

text_box.pack(pady=10)

# ---------------- BUTTON FRAME ----------------
button_frame = tk.Frame(root)
button_frame.pack(pady=15)

# Speak Button
speak_btn = tk.Button(
    button_frame,
    text="Speak",
    width=12,
    height=2,
    command=speak
)

speak_btn.grid(row=0, column=0, padx=10)

# Clear Button
clear_btn = tk.Button(
    button_frame,
    text="Clear",
    width=12,
    height=2,
    command=clear_text
)

clear_btn.grid(row=0, column=1, padx=10)

# Exit Button
exit_btn = tk.Button(
    button_frame,
    text="Exit",
    width=12,
    height=2,
    command=exit_app
)

exit_btn.grid(row=0, column=2, padx=10)

# ---------------- RUN ----------------
root.mainloop()