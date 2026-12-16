import tkinter as tk
import random
#from util import *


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
  def genPreset_turnstile(self, length = 24, seed = 0):
    sto = {"trigger" : ["Push","Coin","Push","None","Coin","Coin","Push"],"outputs" : ["None","None","Turn","None","None","None","Turn"],
      "empty" : ["None","None","None","None","None","None","None"],
      "alp_trigger" : ["None","Coin", "Push"],
      "alp_output" : ["None","Turn"]}
    state = "LOCKED"
    self.runner = self.genPreset_turnstile
    for i in range(length - 7):
      if state == "LOCKED":
        choice = random.randint(0,5)
        if choice == 0:
          sto["trigger"].append("Push")
        elif choice == 1:
          sto["trigger"].append("Coin")
          state = "UNLOCKED"
        else:
          sto["trigger"].append("None")
        sto["outputs"].append("None")
      else:
        choice = random.randint(0,5)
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
