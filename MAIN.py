#PLEASE

import tkinter as tk
from tkinter import messagebox # why does this need to be separate.
#import tkinter.ttk as ttk
from util import * # reusing a vec2 thing I made for a previous project

from mechParts import *
from uiParts import *
from machine import machine

def circle(position, radius, resolution):
  outbox = []
  for i in range(resolution):
    fac = (i / resolution) * math.pi * 2
    outbox.append(
        (position[0] + radius * math.cos(fac),
         position[1] + radius * math.sin(fac))
      )
  return outbox




def e_stepMachine():
  MAINSTATE = "RUN"
  pass
def e_resetMachine():
  MAINSTATE = "EDIT"
  pass


if __name__ == "__main__"  :
  MAINSTATE = "EDIT"
  root = tk.Tk()
  root.configure()
  #root.geometry('720x540')
  root.geometry('612x521')
  root.minsize(612,521)
  root.title("Horrid State Machine")
  #monospaceFont = ("Courier", 10, "normal")

  #machine
  o_board = board(root)
  o_timeline = timeline(root)
  o_adjust = adjuster(root)
  o_board.superframe.grid(row = 0, column = 0, columnspan = 1, sticky = "nw", padx = 3, pady = 3)
  o_adjust.superframe.grid(row = 0, column = 1, sticky = "ne", padx = 3, pady = 3)
  o_timeline.superframe.grid(row = 1, column = 0, columnspan = 4, sticky = "sw", padx = 3, pady = 3)
  root.columnconfigure(0, weight=1)
  root.columnconfigure(1, weight=0)
  root.rowconfigure(0, weight=1)
  root.rowconfigure(1, weight=0)
  o_adjust.setInputEnabled(True)

  o_timeline.testPop()
  #o_board.drawTestShape()
  
  #o_board.drawStateCircle(mechState("TEST"),(60,60))
  sampleStates = []
  sampleTrans = []
  sampleStateNames = ["A","B","C"]
  sampleStatePosts = circle((200,200),130,len(sampleStateNames))
  for i in range(len(sampleStateNames)):
    sampleStates.append(mechState(sampleStateNames[i]))
    o_board.addState(sampleStates[i],sampleStatePosts[i])
  for i in range(len(sampleStates)):
    sampleTrans.append(mechTrans(sampleStates[i],sampleStates[(i-1)%len(sampleStateNames)]))
    o_board.addTransition(sampleTrans[i])
  

  #o_board.clear()
  
  #print(testMssg)
  print("READY")
  # MAIN
  root.mainloop()
