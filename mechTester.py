
from mechParts import *
#from uiParts import *
from machine import *



print("READY - mechTester")
if __name__ == "__main__"  :
  machine.addState("Zero")
  machine.addState("One")
  machine.addState("Two")
  machine.addState("Three")
  machine.addState("Four")
  machine.addTransition("Zero","One", "PLUS")
  machine.addTransition("One","Two", "PLUS")
  machine.addTransition("Two","Four", "PLUS", "MAX")
  machine.addTransition("Three","Two", "MINUS")
  machine.addTransition("Three","One", "MINUS")
  machine.addTransition("One","Zero", "MINUS", "MIN")
  print("TRANSITIONS\n",machine.allTransitions)
  #machine.moveTransition("Three",1,"Two")
  machine.delState("Three")
  #machine.delTransition("Three",0)
  print("TRANSITIONS\n",machine.allTransitions)
  print()
  print()
  print()
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
  machine.takeStep("MINUS")
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
  machine.takeStep("PLUS")
  machine.takeStep("MINUS")
  machine.takeStep("MINUS")
  machine.takeStep("MINUS")
