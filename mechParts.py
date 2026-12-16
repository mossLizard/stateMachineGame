import tkinter as tk
import random

class solution():
  name = ""
  puzzlePath = ""
  solutionSubPath = ""
  def __init__(self, path = "", subPath = ""):
    pass

class puzzle():
  def __init__(self):
    self.data = {}
    self.cases = []
    pass
  def fillTestCases(self, length, number):
    pass
  def genPreset_free(self, length = 24, seed = 0):
    sto = {"trigger" : [],"outputs" : [],
      "empty" : [],
      "alp_trigger" : ["None","in"],
      "alp_output" : ["None","out"]}
    for i in range(length):
      sto["trigger"].append("None")
      sto["outputs"].append("None")
      sto["empty"].append("None")
    self.data = sto
    return sto
  def genPreset_gumballs(self, length = 24, seed = 0):
    sto = {"trigger" : ["+5c","+10c","+5c","Turn"],"outputs" : ["None","None","None","Gum"],
      "empty" : ["None","None","None","None"],
      "alp_trigger" : ["None","+10c","+5c","Turn"],
      "alp_output" : ["None","Gum","Coin","Full"],
           "desc" : "Installed in a gumball machine. Gumballs are 20 cash exactly. Turning the knob when less than 20c is in the machine Returns any stored coins. Turning it with 20c in dispenses a gumball. The machine returns a Full signal if it would go above 20c."}
    acc = 0
    for i in range(length - 3):
      sto["empty"].append("None")
      choice = random.randint(0,3)
      if choice == 0:
        sto["trigger"].append("Turn")
        if acc == 20:
          sto["outputs"].append("Gum")
        elif acc == 0:
          sto["outputs"].append("None")
        else:
          sto["outputs"].append("Coin")
        acc = 0
      elif choice >= 2:
        sto["trigger"].append("+5c")
        if acc == 20:
          sto["outputs"].append("Full")
        else:
          acc = acc + 5
          sto["outputs"].append("None")
      else:
        sto["trigger"].append("+10c")
        if acc >= 15:
          sto["outputs"].append("Full")
        else:
          acc = acc + 10
          sto["outputs"].append("None")
    self.data = sto
    return sto
  
  def genPreset_turnstile(self, length = 24, seed = 0):
    sto = {"trigger" : ["Push","Coin","Push","None","Coin","Coin","Push"],"outputs" : ["None","None","Turn","None","None","None","Turn"],
      "empty" : ["None","None","None","None","None","None","None"],
      "alp_trigger" : ["None","Coin", "Push"],
      "alp_output" : ["None","Turn"],
           "desc" : "Installed in a coin-operated turnstile that starts locked. When a coin is added, the machine unlocks, allowing it to turn when pushed, before locking again."}
    state = "LOCKED"
    for i in range(length - 7):
      sto["empty"].append("None")
      if state == "LOCKED":
        choice = random.randint(0,2)
        if choice == 0:
          sto["trigger"].append("Push")
        elif choice == 1:
          sto["trigger"].append("Coin")
          state = "UNLOCKED"
        else:
          sto["trigger"].append("None")
        sto["outputs"].append("None")
      else:
        choice = random.randint(0,2)
        if choice == 0:
          sto["trigger"].append("Push")
          sto["outputs"].append("Turn")
          state = "LOCKED"
        elif choice == 1:
          sto["trigger"].append("Coin")
          sto["outputs"].append("None")
        else:
          sto["trigger"].append("None")
          sto["outputs"].append("None")
    self.data = sto
    return sto
  def genPreset_compass(self, length = 24, seed = 0):
    sto = {"trigger" : ["None"],"outputs" : ["East"],
      "empty" : ["None"],
      "alp_trigger" : ["None", "Left", "Right"],
      "alp_output" : ["None", "North", "East", "South", "West"],
           "desc" : "Installed in a 'compass' for dead reckoning navigation. Starts pointing east, assumes turns are 90 degrees exactly."}
    state = 1
    for i in range(length-1):
      sto["empty"].append("None")
      choice = random.randint(0,2)
      if choice == 0:
        sto["trigger"].append("Right")
        state = (state + 1)%4
      elif choice == 1:
        sto["trigger"].append("Left")
        state = (state - 1)%4
      else:
        sto["trigger"].append("None")
      sto["outputs"].append(sto["alp_output"][state + 1])
    self.data = sto
    return sto
  
  def genPreset_timer(self, length = 24, seed = 0):
    sto = {"trigger" : ["None"],"outputs" : ["Tick"],
      "empty" : ["None"],
      "alp_trigger" : ["None", "Stop"],
      "alp_output" : ["None", "Tick", "Tock"],
           "desc" : "Installed in a timer chip. When NOT PAUSED, outputs Tick every 4th frame, and Tock 2 frames after. Can be stopped, and it will resume if stop is pressed a second time."}
    acc = 0
    paused = False
    for i in range(length-1):
      sto["empty"].append("None")
      choice = random.randint(0,3)
      if choice == 0:
        sto["trigger"].append("Stop")
        paused = not(paused)
      else:
        sto["trigger"].append("None")
      if paused:
        sto["outputs"].append("None")
      else:
        acc = (acc + 1)%4
        if acc == 0:
          sto["outputs"].append("Tick")
        elif acc == 2:
          sto["outputs"].append("Tock")
        else:
          sto["outputs"].append("None")
    self.data = sto
    return sto
          

class comparison():
  left = "MEM"
  right = 0
  op = "EQUAL" # EQUAL LESS GREATER NOTEQUAL
  def __init__(self, left, right, op = "EQUAL"):
    super()
    if type(left) == str:
      self.left = left
    else:
      self.left = int(left)
    if type(left) == str:
      self.right = right
    else:
      self.right = int(right)
    self.op = op

# an equation that sets a pin to a vlaue
class pinSet():
  pin = "MEM"
  left = "MEM"
  op = "ADD" # ADD SUB MUL MIN MAX
  right = 1
  def __init__(self, pin, left, right, op = "ADD"):
    super()
    self.pin = pin
    if type(left) == str:
      self.left = left
    else:
      self.left = int(left)
    if type(left) == str:
      self.right = right
    else:
      self.right = int(right)
    self.op = op

class mechTrans():
  origin = "" # state name
  destination = ""
  trigger = "None"
  output = "None"
  priority = "HIGH"
  isVital = False
  isLocked = False
  condition = None
  pin = None
  startPos = (0,0)
  endPos = (0,0)
  def __init__(self, origin, destination, trigger="None", output = "None"):
    if(origin == None or destination == None):
      raise Exception("Did not supply destination or origin for transition!")
    print("Creating new transition (", origin, ">", destination, ")")
    self.origin = origin
    self.destination = destination
    self.trigger = trigger
    self.output = output
    self.pin = None
    
  def __str__(self):
    sto = "Transition ({origin} --{trigger}/{output}-> {dest})"
    return sto.format(
      origin = self.origin,
      dest = self.destination,
      trigger = self.trigger,
      output = self.output)
  def __repr__(self):
    return str(self)

class mechState():
  name = "STATE"
  symbol = "salt"
  isVital = False # cannot be removed, can be edited.
  isLocked = False
  isAccepting = False
  paraSet = {}
  position = (0,0)
  def __init__(self, name):
    print("Creating new machine state", name)
    self.name = name
    self.isEssential = False
    self.isLocked = False
    self.paraSet = {}
  def rename(self, newName):
    self.name = newName
  def addParameterOverride(self, paraname, value):
    self.paraSet[paraname] = value
  def removeParameterOverride(self, paraname):
    self.paraSet.pop(paraname)
  def __str__(self):
    sto = "State {name}"
    return sto.format(name = self.name)
  def __repr__(self):
    return str(self)
