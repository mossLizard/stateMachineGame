#PLEASE

import tkinter as tk
from tkinter import messagebox # why does this need to be separate.
from tkinter import simpledialog

from mechParts import *
from uiParts import *
from machine import *

FONTS = {"big" : "* 24",
         "medium" : "* 16"}

PUZZLE = puzzle()
def puzzleSelection():
  root_selector = tk.Tk()
  root_selector.geometry("300x300")
  tk.Label(root_selector, text = "Select a 'puzzle':", font = FONTS["big"]).pack()
  def selectP1(event):
    PUZZLE.genPreset_turnstile()
    root_selector.destroy()
  bttn1 = tk.Button(root_selector, text = "Turnstile", font = FONTS["medium"])
  bttn1.bind("<Button-1>",selectP1)
  bttn1.pack()
  def selectP2(event):
    PUZZLE.genPreset_gumballs()
    root_selector.destroy()
  bttn2 = tk.Button(root_selector, text = "Gumball Machine", font = FONTS["medium"])
  bttn2.bind("<Button-1>",selectP2)
  bttn2.pack()
  def selectP3(event):
    PUZZLE.genPreset_compass()
    root_selector.destroy()
  bttn3 = tk.Button(root_selector, text = "Compass", font = FONTS["medium"])
  bttn3.bind("<Button-1>",selectP3)
  bttn3.pack()
  def selectP4(event):
    PUZZLE.genPreset_timer()
    root_selector.destroy()
  bttn4 = tk.Button(root_selector, text = "Timer", font = FONTS["medium"])
  bttn4.bind("<Button-1>",selectP4)
  bttn4.pack()
  def selectP0(event):
    PUZZLE.genPreset_free()
    root_selector.destroy()
  bttn0 = tk.Button(root_selector, text = "Nothing", font = FONTS["medium"])
  bttn0.bind("<Button-1>",selectP0)
  bttn0.pack()
  root_selector.mainloop()
puzzleSelection()
print("PUZZLEDATA",PUZZLE.data)



def circle(position, radius, resolution):
  outbox = []
  for i in range(resolution):
    fac = (i / resolution) * math.pi * 2
    outbox.append(
        (position[0] + radius * math.cos(fac),
         position[1] + radius * math.sin(fac))
      )
  return outbox


root = tk.Tk()
root.configure()
#root.geometry('720x540')
root.geometry('950x730')
root.minsize(950,730)
root.title("Horrid State Machine")

MAINSTATE = "EDIT"
print(machine)
o_board = board(root)
o_timeline = timeline(root)
o_adjust = adjuster(root)

# clicked one of the states
def e_updateSelection(event):
  o_adjust.clear()
  newSelection = o_board.selection
  # ignoring selectionType because I only have states
  selectedTransitions = machine.allTransitions[newSelection]
  #print("SELECTED", selectedTransitions)
  stateList = machine.listStates()
  for item in selectedTransitions:
    #print("SELC",item)
    
    thisController = o_adjust.addTransition(item)
    thisController.updateStateList(stateList)
    thisController.pullValues()

#idk I'm tired
def e_transitionAdjusted(event, whichBox, what, whom):
  major = False
  if whichBox == "trigger":
    whom.trigger = what
  elif whichBox == "output":
    whom.output = what
  elif whichBox == "destination":
    machine.moveTransition(whom, destination = what)
    major = True
  elif whichBox == "origin":
    major = True
    machine.moveTransition(whom, origin =what)
  if major or True:
    o_board.clear()
    o_board.loadFromMachine(machine)
    o_board.updateSelection(o_board.selection, "STATE")
  else:
    o_board.updateFromMachine(machine)

def e_askDeleteState(event):
  global root
  result = messagebox.askyesno("Delete state", "Delete currently selected state which I could probably go get the name of but?")
  if result:
    machine.delState(o_board.selection)
    o_board.clear()
    o_board.loadFromMachine(machine)
    o_board.updateSelection(o_board.selection, "STATE")

def e_askDeleteTransition(event, transition):
  global root
  #result = messagebox.askyesno("Delete transition", "Delete currently selected state which I could probably go get the name of but?")
  #if result:
  if True:
    machine.delTransition(transition)
    o_board.clear()
    o_board.loadFromMachine(machine)
    o_board.updateSelection(o_board.selection, "STATE")
    
def e_askMakeTransition(event): # AKA going to get your new ID
    machine.addTransition(o_board.selection, o_board.selection, "None", "None")
    e_updateSelection(event)
    #o_board.clear()
    #o_board.loadFromMachine(machine)
    #o_board.updateSelection(o_board.selection, "STATE")

def e_askMakeState(event):
  global root
  result = simpledialog.askstring("New state", "Enter a name for the state",
                                parent=root)
  if type(result) == str:
    machine.addState(result)
    o_board.clear()
    o_board.loadFromMachine(machine)
    o_board.updateSelection(o_board.selection, "STATE")




def checkForWin():
  results = machine.validate()
  winStatus = results[0]
  if winStatus:
    messagebox.showinfo("Passed!!!", "You Win! Test case complete! \nwe only had the budget for one test case sorry. \nalso we don't have \nlike. \na prize or anything so......")
  else:
    if results[1] == "mismatch":
      messagebox.showerror("Mismatch!", "One or more outputs were incorrect for the given inputs!")

def e_stepMachine(event):
  MAINSTATE = "TEST"
  o_board.action = "TEST"
  o_adjust.setInputEnabled(False)
  triggerList = PUZZLE.data["trigger"]
  tick = machine.pins["TICK"]
  if tick < 0:
    machine.takeStep("None")
    o_board.updateCurrent(machine.currentStateName)
  elif tick > len(triggerList) - 1:
    checkForWin()
    e_resetMachine(event)
  else:
    trigger = triggerList[tick]
    machine.takeStep(trigger)
    if machine.checkStep(PUZZLE.data["outputs"][tick]):
      o_timeline.highlight(tick,"okay")
    else:
      o_timeline.highlight(tick,"mismatch")
    o_board.updateCurrent(machine.currentStateName)
def e_resetMachine(event):
  MAINSTATE = "EDIT"
  o_board.action = "SELECT"
  o_adjust.setInputEnabled(True)
  machine.reset()
  for i in range(len(PUZZLE.data["trigger"])):
    o_timeline.highlight(i,"clear")
  pass
  o_board.updateCurrent(None)

o_board.setupHigherEvents({
  "e_updateSelection" : e_updateSelection
  })
o_adjust.setupHigherEvents({
  "e_transitionAdjusted" : e_transitionAdjusted,
  "e_askMakeState" : e_askMakeState,
  "e_askDeleteState" : e_askDeleteState,
  "e_askDeleteTransition" : e_askDeleteTransition,
  "e_askMakeTransition" : e_askMakeTransition
  })





def testMachineSetup():
  testStates = ("Zero","One","Two","Three","Four")
  testTrans = (("Zero","One", "PLUS"),("One","Two", "PLUS"),("Two","Three", "PLUS", "MAX"),
               ("Three","Two", "MINUS"),("Three","One", "MINUS"),("One","Zero", "MINUS", "MIN"),
               ("Four","Four","None"))
  for item in testStates:
    machine.addState(item)
  for item in testTrans:
    if len(item) == 4:
      machine.addTransition(item[0], item[1], item[2], item[3])
    else:
      machine.addTransition(item[0], item[1], item[2])


if __name__ == "__main__"  :
  #monospaceFont = ("Courier", 10, "normal")

  o_board.superframe.grid(row = 0, column = 0, columnspan = 1, sticky = "nw", padx = 3, pady = 3)
  o_adjust.superframe.grid(row = 0, column = 1, sticky = "ne", padx = 3, pady = 3)
  o_timeline.superframe.grid(row = 1, column = 0, columnspan = 4, sticky = "sw", padx = 3, pady = 3)
  o_timeline.controls.buttons["step"].bind('<Button-1>',e_stepMachine)
  o_timeline.controls.buttons["stop"].bind('<Button-1>',e_resetMachine)
  o_adjust.setInputEnabled(True)
  o_adjust.setLists(machine.listStates(),PUZZLE.data)

  #o_timeline.testPop()
  print(PUZZLE.data)
  o_timeline.populate(PUZZLE.data)
  #o_board.drawTestShape()
  
  #o_board.drawStateCircle(mechState("TEST"),(60,60))
  #testMachineSetup()
  machine.addState("Start")
  o_board.loadFromMachine(machine)
  #o_board.clear()
  

  #o_board.clear()
  
  #print(testMssg)
  print("READY")
  # MAIN
  root.mainloop()
