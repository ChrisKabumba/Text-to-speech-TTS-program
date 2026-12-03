import sounddevice as sd 
import soundfile as sf 
import tkinter as tk
from tkinter.filedialog import askopenfile
from tkinter import messagebox
from pathlib import Path
from pypdf import PdfReader
import edge_tts
import asyncio

def play_sound():
    global file_saved

    if file_saved:
        data, fs = sf.read(file_saved)
        sd.play(data, fs)

def stop_sound():
    sd.stop()


def update_interface():
    global file_path, communication, file_saved

    if file_path:
        convert_btn.config(state='normal')
        rm_file_btn.config(state='active')
    else:
        save_btn.config(state='disabled')
        convert_btn.config(state='disabled')
        rm_file_btn.config(state='disabled')

    if communication:
        save_btn.config(state='normal')

def call_saver():
    asyncio.run(save_audio())

async def save_audio():
    global file_path, communication, file_saved
    file_saved = f"{file_path.absolute().parent}\\{file_path.stem}.mp3"
    await communication.save(file_saved)

def pick_file():
    global file_path
    path = askopenfile(
        title="Choose a pdf file", 
        defaultextension='*.pdf',
        filetypes=[('PDF', '*.pdf'), ('All files', '*')]
    )

    file_path = Path(path.name)

    
    if len(file_path.name) > 20:
        file_path_print = f"{file_path.name[:20]}..."
    else:
        file_path_print = file_path.name

    selected_file_label.config(text=f"File: {file_path_print}")
    update_interface()

def remove_file():
    global file_path, communication

    file_path = None
    communication = None

    selected_file_label.config(text="File: ")
    update_interface()
    

def convert():
    global file_path, communication
    try:
        pdf_file = PdfReader(file_path, strict=True)
        all_text = ""

        for page in pdf_file.pages:
            all_text += page.extract_text()

        communication = edge_tts.Communicate(all_text, "en-GB-SoniaNeural")

        update_interface()
    except Exception as exception:
        messagebox.showerror("PDF format", f"{exception.args[0]}")


file_path: Path = None
communication: edge_tts.Communicate = None
file_saved = ""

window = tk.Tk()
window.title('Free PDFs to Speach program')

banner = tk.Label(window, text='Convert PDFs to audio with Microsoft edge_tts')
banner.grid(column=0, row=0, columnspan=3)

pick_file_btn = tk.Button(window, text='Choose file', command=pick_file)
pick_file_btn.grid(column=0, row=1)

convert_btn = tk.Button(window, text='Convert', command=convert)
convert_btn.grid(column=1, row=1)

save_btn = tk.Button(window, text="Save", command=call_saver)
save_btn.grid(column=2, row=1)

selected_file_label = tk.Label(window, text="File: ")
selected_file_label.grid(column=0, row=3, columnspan=2)

rm_file_btn = tk.Button(window, text="❌", command=remove_file)
rm_file_btn.grid(column=2, row=3)

play_button = tk.Button(window, text='▶️', command=play_sound)
play_button.grid(column=0, row=4)


stop_button = tk.Button(window, text='⏹️', command=stop_sound)
stop_button.grid(column=1, row=4)


update_interface()
window.mainloop()
