import sounddevice as sd 
import soundfile as sf 
import tkinter as tk
from tkinter.filedialog import askopenfile
from pathlib import Path
from pypdf import PdfReader
import edge_tts
import asyncio

def call_saver():
    asyncio.run(save_audio())

async def save_audio():
    global file_path, communication
    file = f"{file_path.absolute().parent}\\{file_path.stem}.mp3"
    await communication.save(file)

def pick_file():
    global file_path
    path = askopenfile(
        title="Choose a pdf file", 
        defaultextension='*.pdf',
        filetypes=[('PDF', '*.pdf'), ('All files', '*')]
    )

    file_path = Path(path.name)
    selected_file_label.config(text=f"File: {file_path.name}")
    

def convert():
    global file_path, communication
    pdf_file = PdfReader(file_path, strict=True)
    all_text = ""

    for page in pdf_file.pages:
        all_text += page.extract_text()

    communication = edge_tts.Communicate(all_text, "en-GB-SoniaNeural")


file_path: Path
communication: edge_tts.Communicate

window = tk.Tk()
window.config(width=300)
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
selected_file_label.grid(column=0, row=3)



window.mainloop()
