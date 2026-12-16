import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
from util import *

def rotateVector(vector, angle):
  return (
    vector[0] * math.cos(angle) + vector[1] * math.sin(angle),
    -vector[0] * math.sin(angle) + vector[1] * math.cos(angle)
    )
def addVector(a, b, mul = 1):
  return (a[0] + (b[0] * mul), a[1] + (b[1] * mul))
def scaleVector(a, scalar):
  return (a[0] * scalar, a[1] * scalar)

class board():
  action = "SELECT"
  root = None
  superframe = None
  canvas = None
  states = {} #state name -> shapes "hashes"
  transitions = {} #state name -> index -> shape "hashes"
  selection = ""
  selectionType = ""
  higherEvents = {}
  def __init__(self, root):
    self.root = root
    self.superframe = tk.LabelFrame(root, text = "Board",
                                    relief = tk.SUNKEN, borderwidth = 5)
    self.canvas = tk.Canvas(self.superframe,
                            width=700, height=600,
                            relief = tk.SUNKEN)
    self.canvas.pack()
    states = {}
    transitions = []
    self.currentState = ""
    self.lastTrans = None
    #self.e_stateClick = e_stateClick
    #self.e_arrowClick = e_arrowClick
    #self.canvas.
    print("Board object initialised!")
  # collection of events that point back to MAIN
  def setupHigherEvents(self, higherEvents):
    self.higherEvents = higherEvents
  def clear(self):
    self.canvas.delete('all')
    states = {}
    transitions = {}
  def refresh(self):
    tmpItem = self.canvas.create_rectangle((0,0),(700,600))
    self.canvas.delete(tmpItem)
  def e_stateClick(self, event, stateName):
    if self.action == "SELECT":
      self.updateSelection(stateName, "STATE")
      self.higherEvents["e_updateSelection"](event)
    #self.canvas.after(10,self.refresh)
  def setHighlightState(self, item, itemType, highlight):
    if itemType == "STATE":
      shapes = self.states[item]
      #print(shapes)
      if highlight == "select":
        # shapes should have a list of canvas item IDs
        self.canvas.itemconfigure(shapes[0], outline="red", width = 3) #oval
        #self.canvas.itemconfigure(item[1], fill="red", width = 3) #title label
      elif highlight == "current":
        self.canvas.itemconfigure(shapes[0], outline="green", width = 3)
      else:
        self.canvas.itemconfigure(shapes[0], outline="black", width = 1) #oval
      if item in self.transitions:
        self.setHighlightState(item, "TRANS", highlight)
    elif itemType == "TRANS":
      arrows = self.transitions[item]
      for arrow in arrows:
        if highlight == "select":
          self.canvas.itemconfigure(arrow[0], fill="red", width = 8)
          self.canvas.itemconfigure(arrow[2], fill="red")
        elif highlight == "current":
          self.canvas.itemconfigure(arrow[0], fill="green", width = 4)
          self.canvas.itemconfigure(arrow[2], fill="green")  
        else:
          self.canvas.itemconfigure(arrow[0], fill="black", width = 4)
          self.canvas.itemconfigure(arrow[2], fill="black")    
      
  # makes a circle of points. Cloning it here for easy use.
  def circle(self, position, radius, resolution):
    outbox = []
    for i in range(resolution):
      fac = (i / resolution) * math.pi * -2
      outbox.append(
          (position[0] + radius * math.cos(fac),
           position[1] + radius * math.sin(fac))
        )
    return outbox

  
  def transArrow(self, origin, dest, radius, bend):
    if origin == dest:
      ofset = addVector((350,300), origin, 1)
      magnitude = math.sqrt((ofset[0]*ofset[0]) + (ofset[1]*ofset[1]))
      origPosition = addVector(origin, rotateVector(ofset, 0.3), radius/magnitude)
      destPosition = addVector(origin, rotateVector(ofset, -0.3), radius/magnitude)
      midPosition = addVector(origin, ofset, (radius+bend*2)/magnitude)
      return (origPosition, midPosition, destPosition)
    else:
      ofset = addVector(dest, origin, -1)
      avgPosition = ((dest[0] + origin[0])/2, (dest[1] + origin[1])/2)
      magnitude = math.sqrt((ofset[0]*ofset[0]) + (ofset[1]*ofset[1]))
      direction = (ofset[0]/magnitude, ofset[1]/magnitude)
      origPosition = addVector(origin, direction, radius)
      destPosition = addVector(dest, direction, -1 * radius)
      # the hard maths is done... time for Nonsense
      visibilityOfset = scaleVector(rotateVector(direction, math.pi/2),bend)
      origPosition = addVector(origPosition, visibilityOfset)
      destPosition = addVector(destPosition, visibilityOfset)
      midPosition = addVector(avgPosition, visibilityOfset, 2)
      return (origPosition, midPosition, destPosition)
    

  # draw the state as a circle at the given coords and bind the given function to its elements
  def addState(self, state, position):
    #print("Drawing", state, "at", position) # I love you __str__
    state.position = position
    ovalSize = (50, 50)
    ovalBounds = (
      (position[0] - ovalSize[0],position[1] - ovalSize[1]),
      (position[0] + ovalSize[0],position[1] + ovalSize[1]) )
    thisOval = self.canvas.create_oval(ovalBounds[0],ovalBounds[1],
                                       fill="#EEEEEE",
                                       tags = "")
    def handler(event, stateName = state.name): # create a handler to pass the state name on to the event
      return self.e_stateClick(event, stateName)
    self.canvas.tag_bind(thisOval, '<Button-1>', handler)
    # thank you New Mexico Tech's tkdocs!
    
    thisLabel = self.canvas.create_text(position,
                                        text=state.name,
                                        justify="center",
                                        fill = "#000000"
                                        )
    self.canvas.tag_bind(thisLabel, '<Button-1>', handler)
    self.states[state.name] = [thisOval, thisLabel]
  def addTransition(self, transition):
    stateRadius = 42
    origPosition = transition.origin.position
    destPosition = transition.destination.position
    thisLine = self.transArrow(origPosition, destPosition, stateRadius, 30)
    thisArrow = self.canvas.create_line(thisLine[0], thisLine[1], thisLine[2],
                                         width = 4, smooth = "bezier", arrow="last")
    #thisBox = self.canvas.create_rectangle(
    thisText = str.format("{0} -> {1}\n{2}/{3}",
                          transition.origin.name, transition.destination.name,
                          transition.trigger, transition.output)
    shadowPosition = addVector(thisLine[1], (1,1))
    thisBGLabel = self.canvas.create_text(shadowPosition, fill = "#EEEEEE",
                                        text = thisText,
                                        justify="center")
    thisTopLabel = self.canvas.create_text(thisLine[1],
                                        text = thisText,
                                        justify="center")
    thisTransition = (thisArrow,thisBGLabel,thisTopLabel,transition)
    if not transition.origin.name in self.transitions:
      self.transitions[transition.origin.name] = [thisTransition]
    else:
      self.transitions[transition.origin.name].append(thisTransition)
    
    
  
  def updateSelection(self, newSelection, newSelectionType):
    if self.selection != "":
      self.setHighlightState(self.selection, self.selectionType, "clear")
    self.selection = newSelection
    self.selectionType = newSelectionType
    self.setHighlightState(self.selection, self.selectionType, "select")
    
  def updateCurrent(self, newCurrent):
    if self.currentState != "" or newCurrent == None: #lets me manually clear
      self.setHighlightState(self.currentState, "STATE", "clear")
      if newCurrent == None:
        newCurrent = ""
    self.currentState = newCurrent
    self.setHighlightState(self.currentState, "STATE", "current")




    
  def loadFromMachine(self, machine):
    states = machine.allStates
    #print(states)
    stateCircle = self.circle((350,300),220,len(states))
    circleIndex = 0
    for item in states:
      self.addState(states[item],stateCircle[circleIndex])
      circleIndex = circleIndex + 1
      
    transitions = machine.allTransitions
    for state in transitions:
      self.transitions[state] = []
      for item in transitions[state]:
        #print(state, item)
        self.addTransition(item)
  def updateFromMachine(self, machine):
    for stateName in self.transitions:
      for i in range(len(self.transitions[stateName])):
        item = self.transitions[stateName][i]
        transition = machine.allTransitions[stateName][i]
        thisText = str.format("{0} -> {1}\n{2}/{3}",
                          transition.origin.name, transition.destination.name,
                          transition.trigger, transition.output)
        #print("BBESR",transition, item, thisText)
        self.canvas.itemconfigure(item[1], text = thisText)
        self.canvas.itemconfigure(item[2], text = thisText)
        


class timestrip():
  root = None
  segments = list()
  font = "consolas 10"
  def __init__(self, root, row):
    self.root = root
    superframe = tk.Frame(root, height=30, width = 700)
    self.superframe = superframe
    #self.testLabel = tk.Label(superframe, text = "test")
    #self.testLabel.pack()
    self.row = row
    #self.timelineFont = tkFont.Font(family="Courier", size=8)
  def adjustCols(self, length):
    for i in range(0,length):
      self.root.columnconfigure(i, minsize=24)
  def makeSegment(self, thisInput):
    isBlankSegment = (thisInput == "None" or thisInput == None)
    if isBlankSegment:
      return(tk.Label(self.root, relief = tk.SUNKEN, borderwidth = 1, text = "", font=self.font))
    else:
      return(tk.Label(self.root, relief = tk.RAISED, borderwidth = 1, text = thisInput, font=self.font))
  def clear(self):
    for seg in segments:
      seg.destroy()
  def highlight(self, index, highlight = "okay"):
    segment = self.segments[index]
    if highlight == "okay":
      segment.config(bg = "green", fg = "black")
    elif highlight == "mismatch":
      segment.config(bg = "red", fg = "white")
    else:
      segment.config(bg = "white", fg = "black")
      
  def populate(self, inbox, style = "text"):
    lastInput = "None"
    segments = list()
    segmentLength = list() # how many time steps each input lasts
    for i in range(0,len(inbox)):
      thisInput = inbox[i]
      if True or i == 0 or thisInput != lastInput: # always draw first segment
        thisSegment = self.makeSegment(thisInput)
        segments.append(thisSegment)
        segmentLength.append(1)
      elif thisInput == lastInput:
        segmentLength[len(segmentLength)-1] = segmentLength[len(segmentLength)-1] + 1
      lastInput = thisInput
    stepAcc = 1 #start at 1 to make room for title
    for i in range(0,len(segments)):
      #print(segmentLength[i], "x", segments[i])
      segments[i].config(width=4*segmentLength[i])
      segments[i].grid(row = self.row, column = stepAcc, columnspan = segmentLength[i])
      stepAcc = stepAcc + segmentLength[i]
    self.segments = segments
class timelineControls():
  root = None
  buttons = {}
  def __init__(self, root):
    self.root = root
    superframe = tk.LabelFrame(root, text = "Controls", height=120, relief = tk.SUNKEN, borderwidth = 2)
    self.superframe = superframe
    self.buttons["stop"] = tk.Button(superframe, text = "RESET", font = "* 12")
    self.buttons["step"] = tk.Button(superframe, text = "STEP", font = "* 12")
  def packButtons(self):
    self.buttons["stop"].grid(row = 0, column = 0)
    self.buttons["step"].grid(row = 0, column = 1)

class timeline():
  root = None
  strips = list()
  #superframe = tk.LabelFrame()
  #scrollbar = None
  def __init__(self, root):
    self.root = root
    superframe = tk.LabelFrame(root, text = "Timeline", height=120, relief = tk.SUNKEN, borderwidth = 5)
    self.superframe = superframe
    self.controls = timelineControls(superframe)
    self.controls.packButtons()
    self.controls.superframe.grid(row = 0, column = 0, sticky = "nw")
    self.bars = tk.LabelFrame(superframe, relief = tk.SUNKEN, borderwidth = 2)
    self.bars.grid(row = 0, column = 1)
    superframe.columnconfigure(0, minsize=32)
    superframe.columnconfigure(1, minsize=32)
    print("Timeline object initialised!")
  def testPop(self):
    self.strips = list()
    testStrip = ("a","b","b","a","a","b","None","None","None","a","a","b","b","b","a")
    for i in range(0,3):
      self.strips.append(timestrip(self.bars, i))
      self.strips[i].populate(testStrip)
      #self.strips[i].superframe.grid(row=0,column = i)
    self.strips[i].adjustCols(15)
  ## populate timeline based on lists o inputs and outputs
  def populate(self, data):
    self.strips = list()
    trigger = data["trigger"]
    outputs = data["outputs"]
    self.strips.append(timestrip(self.bars, 0))
    self.strips.append(timestrip(self.bars, 1))
    self.strips[0].populate(trigger)
    self.strips[1].populate(outputs)
  ## populate timeline based on lists o inputs and outputs
  def clear(self):
    pass
  def highlight(self, index, highlight = "okay"):
    if index < 0:
      return False
    for strip in self.strips:
      strip.highlight(index, highlight)

class transControls():
  IE = True
  def __init__(self, root, transition):
    self.root = root
    self.boxes = {}
    superframe = tk.Frame(root, relief = tk.RIDGE)
    self.superframe = superframe
    self.boundTrans = transition # wish that were me...
    # ACTUAL description: points to the transition this controls. Hopefully.
    layout = (("origin",     0,0,"state"  ),
              ("destination",0,2,"state"  ),
              ("trigger",    1,0,"trigger"),
              ("output",     1,2,"output" ))
    for box in layout:
      #self.outvars[bttn[0]] = tk.StringVar()
      self.boxes[box[0]] = ttk.Combobox(superframe,
                                           width = 6, state = "readonly")
      self.boxes[box[0]].grid(row=box[1], column=box[2])
      def handler(event, whichBox = box[0]):
        #print(self.boxes[whichBox], whichBox, self.boxes[whichBox].current())
        selcIndex = self.boxes[whichBox].current()
        selcItem = self.boxes[whichBox]["values"][selcIndex]
        self.higherEvents["e_transitionAdjusted"](event, whichBox, selcItem, self.boundTrans)
        #whichBox, self.boxes[whichBox].current()
      self.boxes[box[0]].bind("<<ComboboxSelected>>",handler)
    tk.Label(superframe, text = "->").grid(row=0, column=1)
    tk.Label(superframe, text = "/").grid(row=1, column=1)
    self.deleteButton = tk.Button(superframe, text = "X")
    self.deleteButton.grid(row=0, column=3, columnspan=1)
    def handlerDel(event, transition = self.boundTrans):
      self.higherEvents["e_askDeleteTransition"](event, self.boundTrans)
      self.destroy()
    self.deleteButton.bind("<Button-1>", handlerDel)
    
  def setupHigherEvents(self, higherEvents):
    self.higherEvents = higherEvents
      
  def destroy(self):
    self.superframe.destroy()
  def setInputEnabled(self, enabled):
    for item in self.boxes:
      if enabled:
        self.boxes[item].configure(state = "readonly")
        self.deleteButton.configure(state = "normal")
      else:
        self.boxes[item].configure(state = "disabled")
        self.deleteButton.configure(state = "disabled")
  def updateStateList(self, stateList):
    self.boxes["origin"]["values"] = stateList
    if self.boxes["origin"].current() < 0:
      self.boxes["origin"].current(0)
    self.boxes["destination"]["values"] = stateList
    if self.boxes["destination"].current() < 0:
      self.boxes["destination"].current(0)
  def updateIOList(self, inputs, outputs):
    self.boxes["trigger"]["values"] = inputs
    if self.boxes["trigger"].current() < 0:
      self.boxes["trigger"].current(0)
    self.boxes["output"]["values"] = outputs
    if self.boxes["output"].current() < 0:
      self.boxes["output"].current(0)
  def pullValues(self):
    self.boxes["origin"].set(self.boundTrans.origin.name)
    self.boxes["destination"].set(self.boundTrans.destination.name)
    self.boxes["trigger"].set(self.boundTrans.trigger)
    self.boxes["output"].set(self.boundTrans.output)

    

class stateControls():
  IE = True
  root = None
  buttons = {}
  def __init__(self, root):
    self.root = root
    self.superframe = tk.Frame(root, relief = tk.RIDGE)
    self.buttons["delete"] = tk.Button(self.superframe, text = "Delete State")
    self.buttons["add"] = tk.Button(self.superframe, text = "Add State")
    # pin set controller goes here
    self.buttons["delete"].pack()
    self.buttons["add"].pack()
    print("State controls initialised!")
  def setupHigherEvents(self, higherEvents):
    self.higherEvents = higherEvents
    self.buttons["add"].bind("<Button-1>", higherEvents["e_askMakeState"])
    self.buttons["delete"].bind("<Button-1>", higherEvents["e_askDeleteState"])
  def setInputEnabled(self, enabled):
    for item in self.buttons:
      if enabled:
        self.buttons[item].configure(state = "normal")
      else:
        self.buttons[item].configure(state = "disabled")

class adjuster():
  root = None
  transShapes = []
  stateList = []
  triggerList = []
  outputList = []
  #superframe = rk.LabelFrame()
  
  # wish I could do that
  # ACTUAL description: packs the transition controller object in the list.
  def packTrans(self, item):
    item.superframe.pack(padx = 1, pady=4)
  def updateTrans(self):
    for i in range(len(self.transShapes)):
      item = self.transShapes[i]
      item.updateStateList(self.stateList)
      item.updateIOList(self.triggerList, self.outputList)
      #print(i, stateList, item)
  def __init__(self, root):
    self.root = root
    self.superframe = tk.LabelFrame(root, text="Configure", width=150, relief = tk.SUNKEN, borderwidth = 5)
    self.modeLabel = tk.Label(self.superframe, text="Click a state to edit!")
    self.modeLabel.pack(fill = "both")
    # TODO: rename stateViewFrame
    self.stateViewFrame = tk.LabelFrame(self.superframe)
    self.stateViewFrame.pack(fill = "x")
    self.stateControls = stateControls(self.stateViewFrame)
    self.stateControls.superframe.pack(fill = "x")
    self.stateViewFrame = tk.LabelFrame(self.superframe, text="Transitions")
    self.addButton = tk.Button(self.stateViewFrame, text = "Add Transition")
    self.addButton.pack()
    #self.transShapes.append(transControls(self.stateViewFrame))
    self.stateViewFrame.pack()
    self.higherEvents = {}
    self.descFrame = tk.LabelFrame(self.superframe, text="Puzzle")
    self.descFrame.pack()
    self.desc = tk.Label(self.descFrame, wraplength = 180, justify = "left",
                         text = "And those that perish in the sea, the sea shall not hold them! Though they be broken and scattered, they will be made whole!")
    self.desc.pack()
    #self.updateTrans()
    print("Adjuster object initialised!")
  # collection of events that point back to MAIN
  def setupHigherEvents(self, higherEvents):
    self.higherEvents = higherEvents
    self.stateControls.setupHigherEvents(higherEvents)
    self.addButton.bind("<Button-1>", self.higherEvents["e_askMakeTransition"])
    #e_transitionAdjusted
    #e_askMakeState
  def setLists(self, states, puzzleData):
    self.stateList = states
    self.triggerList = puzzleData["alp_trigger"]
    self.outputList = puzzleData["alp_output"]
    if "desc" in puzzleData:
      self.desc.config(text = puzzleData["desc"])
  def clear(self):
    for item in self.transShapes:
      item.destroy()
     # print("REMOVED",item.boundTrans)
    self.transShapes = []
    #print("STS",self.transShapes)
  def addTransition(self, transition):
    thisController = transControls(self.stateViewFrame, transition)
    self.transShapes.append(thisController)
    self.packTrans(thisController)
    thisController.setupHigherEvents(self.higherEvents)
    thisController.updateIOList(self.triggerList, self.outputList)
    return thisController
    #print("STS",self.transShapes)
  #def clearTransitions()
  def setInputEnabled(self, enabled):
    self.stateControls.setInputEnabled(enabled)
    for item in self.transShapes:
      item.setInputEnabled(enabled)
    if enabled:
      self.addButton.configure(state = "normal")
    else:
      self.addButton.configure(state = "disabled")


