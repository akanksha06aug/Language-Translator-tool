import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

# Language codes
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

# Translation function
def translate():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Please enter some text.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, str(e))

# Main window
root = tk.Tk()
root.title("Language Translator")
root.geometry("700x500")

tk.Label(root, text="Enter Text", font=("Arial", 12)).pack(pady=5)

input_text = tk.Text(root, height=8, width=70)
input_text.pack()

frame = tk.Frame(root)
frame.pack(pady=10)

source_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
source_lang.current(0)
source_lang.grid(row=0, column=0, padx=10)

target_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
target_lang.current(1)
target_lang.grid(row=0, column=1, padx=10)

translate_btn = tk.Button(frame, text="Translate", command=translate)
translate_btn.grid(row=0, column=2, padx=10)

tk.Label(root, text="Translated Text", font=("Arial", 12)).pack(pady=5)

output_text = tk.Text(root, height=8, width=70)
output_text.pack()

root.mainloop()