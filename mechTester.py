
from mechParts import *
#from uiParts import *
from machine import *



print("READY - mechTester")
if __name__ == "__main__"  :
  machine.addState("Zero")
  machine.addState("One")
  machine.addState("Two")
  machine.addState("Three")
  machine.addTransition("Zero","One", "PLUS")
  machine.addTransition("One","Two", "PLUS")
  machine.addTransition("Two","Three", "PLUS", "MAX")
  machine.addTransition("Three","Two", "MINUS")
  machine.addTransition("Two","One", "MINUS")
  machine.addTransition("One","Zero", "MINUS", "MIN")
  print("STATES\n",machine.allStates)
  print("TRANSITIONS\n",machine.allTransitions)
  print()
  print()
  print()
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
