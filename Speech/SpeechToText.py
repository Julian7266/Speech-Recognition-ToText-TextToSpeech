import tkinter as tk
import speech_recognition as sr
from tkinter import messagebox
 
def SpeechToText():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            audio = r.listen(source)
            text = r.recognize_google(audio)
            txtSpeech.insert(tk.END, text + "\n")
        except sr.UnknownValueError:
            txtSpeech.insert(tk.END, "Could not understand audio\n")
        except sr.RequestError as e:
            txtSpeech.insert(tk.END, "Error: {0}\n".format(e))
def ExitSpeech():
    iExit = messagebox.askquestion("Exit", "Confirm if you want to exit?")
    if iExit == "yes":
        messagebox.showinfo("Exit Speech", "Good bye")
        root.destroy()
def ResetSpeech():
    txtSpeech.delete("1.0", tk.END)
 
root = tk.Tk()
root.title("Speech To Text")
 
RootFrame = tk.Frame(root, width=1000, height=600, bd=20, bg="light grey")
RootFrame.pack()
 
MainFrame = tk.Frame(RootFrame, width =980, height=580, bd=20)
MainFrame.pack()
 
lblTitle = tk.Label(MainFrame, font=("arial", 90, "bold"), width=20, text="Speech To Text")
lblTitle.pack()
 
txtSpeech = tk.Text(MainFrame, font=("arial", 30, "bold"), width=70, height=13)
txtSpeech.pack()
 
btnConvert = tk.Button(MainFrame, font=("arial", 30, "bold"), width=20, height=2, text="Convert", command=SpeechToText)
btnConvert.pack(side="left", padx=10)
 
btnReset = tk.Button(MainFrame, font=("arial", 30, "bold"), width=20, height=2, text="Reset", command=ResetSpeech)
btnReset.pack(side="left", padx=10)
 
root.mainloop()




    
