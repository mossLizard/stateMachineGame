from mechParts import *

class machine():
  currentStateName = None
  puzzle = puzzle(isDummy = True) #dummy puzzle
  allStates = {} # ALL states tracked by the machine; indexed by name
  allTransitions = {} # transitions to new states; indexed by origin state name
  mechParameters = {} # maths inputs
  flags = {}
    # mismatch : Found a mismatch in this test case
    # fellInThePit : Entered a "pit" state that has no exit transitions.
    # breakpoint : reached a breakpoint; pause unless in verifying stage
    # autoplaying : If true, the machine advances to the next test case automatically.
    # verifying : True when the machine is running test cases in the background to verify a solution.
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
