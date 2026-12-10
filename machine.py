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
  
  def runTransition(self, transition):
    self.currentStateName = transition.destination.name
    self.output = transition.output
    self.flags["needTransition"] = False
    if transition.pin != None:
      self.runPinSet(transition.pin)
  
  def addState(self, stateName, stateData = {}):
    self.allStates[stateName] = mechState(stateName)
    if len(self.allStates) <= 1:
      self.currentStateName = stateName
      print("  Machine now starts at state",stateName)
  
  def addTransition(self, origin, destination, trigger, output = "NONE"):
    originNode = list()
    if origin in self.allTransitions:
      originNode = self.allTransitions[origin]
    newTransition = mechTrans(
      self.allStates[origin],
      self.allStates[destination],
      trigger, output)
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
    currentStateName = self.currentStateName
    if loud:
      print(str.format("STEP: {state}{pins} * {trigger}",
                       state = currentStateName,
                       trigger = trigger,
                       pins = self.pins))
    matchingTransitions = list()
    trans_high = list()
    trans_mid = list()
    trans_low = list()
    if currentStateName in self.allTransitions: # get list of exit transitions
      matchingTransitions = self.allTransitions[currentStateName]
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
        print("  No. of TRANSITIONS FROM", currentStateName, ":", len(matchingTransitions))
        print("  VALID HIGH", trans_high)
        print("  VALID MID ", trans_mid)
        print("  VALID LOW ", trans_low)
      self.flags["needTransition"] = True
      if self.flags["needTransition"]:
        for trh in trans_high:
          if trh.condition == None:
            self.runTransition(trh)
            break
          thisEval = self.runCompare(trh.condition)
          if thisEval:
            self.runTransition(trh)
            break
      if self.flags["needTransition"]: #will be false if a transition was taken earlier
        for trm in trans_mid:
          if trm.condition == None:
            self.runTransition(trm)
            break
          thisEval = self.runCompare(trm.condition)
          if thisEval:
            self.runTransition(trm)
            break
      if self.flags["needTransition"]:
        for trl in trans_low:
          if trl.condition == None:
            self.runTransition(trl)
            break
          thisEval = self.runCompare(trl.condition)
          if thisEval:
            self.runTransition(trl)
            break
      if loud:
        print(str.format("  {state}{pins}",state = self.currentStateName,pins = self.pins))


          
    else:
      self.flags["fellInThePit"] = True
      print("I FELL IN IT, THE PIT")
    
machine = machine()
