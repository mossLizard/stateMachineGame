import tkinter as tk
#from util import *


class solution():
  name = ""
  puzzlePath = ""
  solutionSubPath = ""
  def __init__(self, path = "", subPath = ""):
    pass

class puzzle():
  name = ""
  path = ""
  def __init__(self, path = "", isDummy = False, isResponsive = False):
    self.isDummy = isDummy
    if isDummy:
      self.name = "dummy"
      self.path = None
      self.isResponsive = isResponsive
  def genTestCase(self, index, ofset, delay):
    return {"NYI"}

class mechTrans():
  origin = "" # state name
  destination = ""
  trigger = ""
  output = ""
  isVital = False
  isLocked = False
  conditionType = "None"
  conditionVar = "A"
  def __init__(self, origin, destination, trigger):
    if(origin == None or destination == None):
      raise Exception("Did not supply destination or origin for transition!")
    print("Creating new transition (", origin, ">", destination, ")")
    self.origin = origin
    self.destination = destination
    
  def __str__(self):
    sto = "Transition ({origin} > {dest})"
    return sto.format(origin = self.origin, dest = self.destination)

class mechState():
  name = "STATE"
  symbol = "salt"
  isVital = False # cannot be removed, can be edited.
  isLocked = False
  isAccepting = False
  paraSet = {}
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
