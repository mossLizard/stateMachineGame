from mechParts import *

class machine():
  currentStateName = None
  puzzle = puzzle(isDummy = True) #dummy puzzle
  allStates = {}
  allTransitions = {}
  mechParameters = {}
  flags = {}
  def __init__(self):
    super()
    
  def addState(self, stateName, stateData = {}):
    self.allStates[stateName] = mechState(stateName)
    if len(allStates) <= 1:
      self.currentStateName = stateName
  
  def addTransition(self, origin, destination, trigger):
    originNode = list()
    if origin in self.allTransitions:
      originNode = self.allTransitions[origin]
    newTransition = mechTrans(self.allStates[origin], self.allStates[destination])
    originNode.append(newTransition)
    self.allTransitions[origin] = originNode
    
  def moveTransition(self, oldOrigin, transIndex, origin = None, destination = None):
    print("Moving transition", oldOrigin, ">", transIndex)
    if type(destination) == "string":
      print(" Assigning DESTINATION", destination)
    elif type(origin) == "string":
      print("  Assigning ORIGN", origin)
      
  def setParamsFromState(self, stateName):
    pass
    
  def test_getCurrentState(self):
    print(currentState)
  def takeStep(self, trigger):
    print("  TRIG",trigger)
    matchingTransitions = list()
    if currentStateName in matchingTransitions:
      matchingTransitions = allTransitions[currentStateName]
    else:
      self.flags["fellInThePit"] = True
    
    # get current state
machine = machine()
