#PLEASE

import tkinter as tk
from tkinter import messagebox # why does this need to be separate.
#import tkinter.ttk as ttk
from util import * # reusing a vec2 thing I made for a previous project

from mechParts import *
from uiParts import *


if __name__ == "__main__"  :
  root = tk.Tk()
  root.configure()
  root.geometry('720x540')
  root.minsize(600,400)
  root.title("PLEease")
  #monospaceFont = ("Courier", 10, "normal")

  o_machine = None
  o_board = board(root)
  o_timeline = timeline(root)
  o_adjust = adjuster(root)
  o_board.superframe.grid(row = 0, column = 0, columnspan = 1, sticky = "nw")
  o_adjust.superframe.grid(row = 0, column = 1, sticky = "ne")
  o_timeline.superframe.grid(row = 1, column = 0, columnspan = 3, sticky = "s")
  root.columnconfigure(0, weight=1)
  root.columnconfigure(1, weight=0)
  root.rowconfigure(0, weight=1)
  root.rowconfigure(1, weight=0)

  o_timeline.testPop()
  o_board.clear()
  o_board.drawStateCircle(mechState("TEST"),vec2(60,60))
  
  #print(testMssg)
  print("READY")
  # MAIN
  root.mainloop()
