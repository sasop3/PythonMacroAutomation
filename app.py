import pyautogui
import tkinter as tk
from tkinter import ttk

def OCR(numberOfPages):
    ScreenX,ScreenY = pyautogui.size()
    loopcount = numberOfPages
    pyautogui.FAILSAFE = True
    mouseX,mouseY = pyautogui.position()


    for x in range(loopcount):
        firefoxpos = pyautogui.locateOnScreen("resources/images/firefox.png",confidence=0.9)
        firefoxpos = pyautogui.center(firefoxpos)
        pyautogui.leftClick(firefoxpos)

        pyautogui.leftClick(138,23) #click first tab on firefox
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


        pyautogui.leftClick(firefoxpos)
        pyautogui.sleep(0.25)
        pyautogui.press('right')



        notepad = pyautogui.locateOnScreen("resources/images/notepad.png",confidence=0.9)
        notepad = pyautogui.center(notepad)
        pyautogui.leftClick(notepad)

        pyautogui.hotkey('ctrl','v')
        for x in range(3):
            pyautogui.press('enter')
window = tk.Tk()
window.title(string="AR OCR Automation")
window.geometry(newGeometry="400x500")
window.resizable(height=False,width=False)

browserlabel = tk.Label(window,text="browser",font=("",13,""))
combo_box = ttk.Combobox(
    window,
    values=["Google Chrome","Firefox","Microsoft Edge","Other"],
    state="readonly"
)

numOfpageslabel=tk.Label(window,text="Number of pages",font=("",13,""))
numSpinner = ttk.Spinbox(window,from_=0,to=float('inf'))



browserlabel.pack()
combo_box.pack()
numOfpageslabel.pack()
numSpinner.pack()

window.mainloop()


