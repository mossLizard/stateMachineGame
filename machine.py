from mechParts import *

class machine():
  currentStateName = None
  puzzle = puzzle(isDummy = True) #dummy puzzle
  allStates = {} # ALL states tracked by the machine; indexed by name
  allTransitions = {} # transitions to new states; indexed by origin state name
  mechParameters = {} # maths inputs
  pins = {"MEM" : 0} # i/o puzzle pins. Always includes MEM.
  flags = {}
    # mismatch : Found a mismatch in this test case
    # fellInThePit : Entered a "pit" state that has no exit transitions.
    # breakpoint : reached a breakpoint; pause unless in verifying stage
    # autoplaying : If true, the machine advances to the next test case automatically.
    # verifying : True when the machine is running test cases in the background to verify a solution.
  def __init__(self):
    super()

  def readPinOrKeep(self, val):
    if type(val) == "int" or type(val) == "float":
      return int(compare.left)
    elif val in pins:
      return pins[compare.left]

  def runCompare(self, compare):
    left = self.readPinOrKeep(compare.left)
    right = self.readPinOrKeep(compare.right)
    if left != None and right != None:
      if compare.op == "EQUAL":
        return left == right
      elif compare.op == "NOTEQUAL":
        return left != right
      elif compare.op == "LESS":
        return left < right
      elif compare.op == "GREATER":
        return left > right
    print("COMPARE ISSUE", compare.left, compare.op, compare.right)
    return False
  
  def runPinSet(self, pinSet):
    left = self.readPinOrKeep(pinSet.left)
    right = self.readPinOrKeep(pinSet.right)
    if left != None and right != None:
      if pinSet.op == "ADD":
        self.pins[pinSet.pin] = left + right
      elif inSet.op == "SUB":
        self.pins[pinSet.pin] = left - right
      elif inSet.op == "MUL":
        self.pins[pinSet.pin] = left * right
      elif inSet.op == "MIN":
        self.pins[pinSet.pin] = min(left, right)
      elif inSet.op == "MAX":
        self.pins[pinSet.pin] = max(left, right)
    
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
  def test_getCurrentState(self):
    print(currentState)

  # takes a lits of transitions and runs comparisons to see which of them is able to be taken
  def judgeTransition(self, transitions):
    print()
  
  def takeStep(self, trigger, loud = True):
    if loud:
      print("  TRIG", trigger)
      print("  PINS", self.pins)
    self.setPinsFromState(currentStateName)
    matchingTransitions = list()
    trans_high = list()
    trans_mid = list()
    trans_low = list()
    if currentStateName in matchingTransitions: # get list of exit transitions
      matchingTransitions = allTransitions[currentStateName]
      # filter by trigger
      for thisTrans in matchingTransitions:
        if (thisTrans.trigger == trigger):
          # list.remove(thisTrans)
          # sort by priority
          if thisTrans.priority == "MID":
            trans_mid.append(thisTrans)
          elif thisTrans.priority == "LOW": # could probanly do a switch case here but oh well
            trans_low.append(thisTrans)
          else: # HIGH
            trans_high.append(thisTrans)
      if loud:
        print("  POSSIBLE TRANSITIONS", len(matchingTransitions))
        print("  HIGH", trans_high)
        print("  MID ", trans_mid)
        print("  LOW ", trans_low)
    else:
      self.flags["fellInThePit"] = True
    
    # get current state
machine = machine()
