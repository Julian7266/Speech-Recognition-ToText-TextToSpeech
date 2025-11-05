from tkinter import *
from tkinter import ttk
import tkinter.messagebox
import pyttsx3

sapi = pyttsx3.init()
rate = sapi.getProperty('rate')
sapi.setProperty('rate', 125)

class TextToSpeech:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Text-to-Speech App")
        self.root.geometry("1360x700+0+0")
        self.root.resizable(width=False, height=False)

        MainFrame = Frame(self.root, bd=10, width=1350, height=700, relief=RIDGE, bg="cadet blue")
        MainFrame.grid()

        TitleFrames = Frame(MainFrame, bd=7, width=1320, height=100, relief=RIDGE)
        TitleFrames.grid(row=0, column=0)

        MathsFrame = Frame(MainFrame, bd=7, width=1340, height=480,bg="cadet blue", relief=RIDGE)
        MathsFrame.grid(row=1, column=0)

        LeftFrame = Frame(MathsFrame, bd=5, width=1000, height=48, pady=20, padx=10, relief=RIDGE)
        LeftFrame.grid(row=0, column=0, padx=1, pady=2)

        ButtonFrame = Frame(MathsFrame, bd=5, width=320, height=480, padx=2, relief=RIDGE)
        ButtonFrame.grid(row=0, column=1)

        def TextSapi():
            TextInput = txtEnterText.get("1.0", "end-1c")
            sapi.say(TextInput)
            sapi.runAndWait()

        def ChangeVoice():
            TextInput = txtEnterText.get("1.0", "end-1c")
            voices = sapi.getProperty('voices')
            for voice in voices:
                sapi.setProperty('voice', voice.id)
                sapi.say(TextInput)
            sapi.runAndWait()
            
        def SpeechRate():
            sapi.say("Hello! My curent speaking rate is " + str(rate))
            sapi.runAndWait()
        
        def iExit():
            sapi.say("Confirm if you want to exit")
            sapi.runAndWait()
            iExit = tkinter.messagebox.askyesno("Text To Speech", "Confirm if you want to exit")
            if iExit > 0:
                root.destroy()
                return


        self.lblTitle = Label(TitleFrames, font=('arial', 50, 'bold'), text="Text To Speech", bd=7, bg="cadet blue")
        self.lblTitle.grid(row=0, column=0, padx=222)

        txtEnterText = Text(LeftFrame, heigh=8, width=30, bg="light yellow", font=("Courier", 40, 'bold'))
        txtEnterText.grid(row=0, column=0)

        self.btnReadText = Button(ButtonFrame, pady=1, bd=4, fg="black", font=('arial', 30, 'bold'), padx=25,
                                  width=11, height=2, text="Read Text", bg="cadet blue", command=TextSapi)
        self.btnReadText.grid(row=0, column=0, padx=2)

        self.btnSpeechRate = Button(ButtonFrame, pady=1, bd=4, fg="black", font=('arial', 30, 'bold'), padx=25, width=11, height=2, text="Speech Rate", command=SpeechRate)                 
        self.btnSpeechRate.grid(row=2, column=0, padx=2)

        self.btnChangeVoice = Button(ButtonFrame, pady=1, bd=4, fg="black", font=('arial', 30, 'bold'), padx=25, width=11, height=2, text="Change Voice", command=ChangeVoice)
        self.btnChangeVoice.grid(row=4, column=0, padx=2)

        self.btnExit = Button(ButtonFrame, pady=1, bd=4, fg="black", font=('arial', 30, 'bold'), padx=25,
                              width=11, height=2, text='Exit', bg="cadet blue", command=iExit)
        self.btnExit.grid(row=3, column=0, padx=2)

if __name__ == '__main__':
    root = Tk()
    application = TextToSpeech(root)
    root.mainloop()
