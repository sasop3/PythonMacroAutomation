import pyautogui
import tkinter as tk
import math as math
from ttkbootstrap import ttk


def OCR(numberOfPages,browserType):
    ScreenX,ScreenY = pyautogui.size()
    loopcount = numberOfPages
    pyautogui.FAILSAFE = True
    mouseX,mouseY = pyautogui.position()
    browserOption = ""
    match browserType:
        case "Google Chrome":
            browserOption = "googlechrome.png"
        case "Firefox":
            browserOption = "firefox.png"
        case "Microsoft Edge":
            browserOption = "edge-logo.png"
    
    for x in range(loopcount):
        browserpos = pyautogui.locateOnScreen("resources/images/" + browserOption ,confidence=0.9)
        browserpos = pyautogui.center(browserpos)
        pyautogui.leftClick(browserpos)

        pyautogui.leftClick(138,23) #click first tab on browser
        snippos = pyautogui.locateOnScreen("resources/images/snippingtool.png",confidence=0.9)
        snippos = pyautogui.center(snippos)
        pyautogui.leftClick(snippos)
        pyautogui.sleep(0.5)

        newbuttonpos = pyautogui.locateOnScreen("resources/images/newbutton.png",confidence=0.99)
        newbuttonpos = pyautogui.center(newbuttonpos)
        pyautogui.leftClick(newbuttonpos)


        pyautogui.moveTo(163,121)
        pyautogui.dragTo(1749,1000)


        pyautogui.sleep(0.7) 
        try:
            extractbuttonpos = pyautogui.locateOnScreen("resources/images/extractbutton.png",confidence=0.8)
        except pyautogui.imagesNotFoundException:
            try:    
                extractbuttonpos = pyautogui.locateOnScreen("resources/images/extractbutton2.png",confidence=0.7)
            except pyautogui.imagesNotFoundException:
                extractbuttonpos = pyautogui.locateOnScreen("resources/images/extractbutton3.png",confidence=0.7)


        extractbuttonpos = pyautogui.center(extractbuttonpos)
        pyautogui.leftClick(extractbuttonpos)
        pyautogui.sleep(2) 


        copybutton = pyautogui.locateOnScreen("resources/images/copyallbutton2.png",confidence=0.9)

        copybutton = pyautogui.center(copybutton)
        pyautogui.leftClick(copybutton)
        pyautogui.sleep(0.7)


        pyautogui.leftClick(browserpos)
        pyautogui.sleep(0.25)
        pyautogui.press('right')



        notepad = pyautogui.locateOnScreen("resources/images/notepad.png",confidence=0.9)
        notepad = pyautogui.center(notepad)
        pyautogui.leftClick(notepad)

        pyautogui.hotkey('ctrl','v')
        for x in range(3):
            pyautogui.press('enter')


def test():
    numPages = int(numSpinner.get())
    browserTarget = combo_box.get()
    OCR(numPages,browserTarget)
    
window = tk.Tk()
screen_height = window.winfo_screenheight()
screen_width = window.winfo_screenwidth()
x = (screen_width / 2) - (400/2)
y = (screen_height / 2) - (300/2)
style = ttk.Style()
style.theme_use("alt")
window.title(string="AR OCR Automation")
window.geometry(f'{400}x{300}+{int(x)}+{int(y)}') #places window in the middle
window.resizable(height=False,width=False)
browserlabel = tk.Label(window,text="browser",font=("",13,""))
combo_box = ttk.Combobox(
    window,
    values=["Google Chrome","Firefox","Microsoft Edge","Other"],
    state="readonly"
    
)
combo_box.set("Google Chrome") #default option
numOfpageslabel=tk.Label(window,text="Number of pages",font=("",13,""))
numSpinner = ttk.Spinbox(window,from_=0,to=float('inf'))
OCRbutton = ttk.Button(window,command=test,text="Start OCR",width=20)



browserlabel.pack(pady=10)
combo_box.pack(pady=0)
numOfpageslabel.pack(pady=10)
numSpinner.pack(pady=0)
OCRbutton.pack(pady=30)
window.mainloop()


