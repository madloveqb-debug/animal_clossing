from tkinter import
win = Tk()
win.mainloop()
win.geometry('200x200')
win.title('앤 해서웨이')
win.option_add('*font','맑은고딕 25')

import tkinter as tk

win = tk.Tk()

win.iconphoto(False, tk.PhotoImage(file='AH.png'))

win.mainloop

from tkinter import *

win = Tk()
lab = Label(win)
lab.config(text='라벨')
lab.pack()
win.mainloop()

from tkinter import *

win = Tk()
lab = Label(win)

img = PhotoImage(file='AH.png', master=win)

lab.config(image=img)

lab.pack()
win.mainloop()