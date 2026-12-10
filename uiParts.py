import tkinter as tk
import tkinter.font as tkFont
from util import *
import stampUtil


class board():
  root = None
  #superframe = tk.LabelFrame()
  #canvas = tk.Canvas()
  stamps = []
  trackedIDs = []
  def __init__(self, root):
    self.root = root
    self.superframe = tk.LabelFrame(root, text = "Board", relief = tk.SUNKEN, borderwidth = 5)
    self.canvas = tk.Canvas(self.superframe)
    self.canvas.pack()
    print("Board object initialised!")
  def refresh(self):
    for dh in trackedIDs:
      pass
  def drawStateCircle(self, state, pos, isActive = False):
    print("Printing state", state)
    circlePoints = list()
    circleRes = 36
    for i in range(0,circleRes):
      circlePoints.append(vec2(50,0).rotated_deg(720/circleRes))
    circle = stampUtil.stamp(pos)
    circle.loadStamp("open")
    circle.append(circlePoints)
    #outputIDs[i] = canvas.create_polygon(*tmpCoordList,
    #  fill = thisFill, outline = outlineColor)
    self.stamps.append(circle)
    self.trackedIDs.append(circle.draw(self.canvas))
    #print(self.trackedIDs)
    #print(circlePoints)
  def clear(self):
    for i in range(len(self.trackedIDs)):
      self.canvas.delete(self.trackedIDs[i])
    print("Board cleared")
    print(self.stamps)




class timestrip():
  root = None
  segments = list()
  timelineFont = None
  def __init__(self, root, row):
    self.root = root
    superframe = tk.Frame(root, height=30, width = 500)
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
      return(tk.Label(self.root, relief = tk.RIDGE, borderwidth = 1, text = "☉"))
    else:
      return(tk.Label(self.root, relief = tk.RAISED, borderwidth = 1, text = thisInput))
  def clear(self):
    for seg in segments:
      seg.destroy()
  def popMetronome(self, length):
    pass
  def populate(self, inbox, style = "text"):
    lastInput = "None"
    segments = list()
    segmentLength = list() # how many time steps each input lasts
    for i in range(0,len(inbox)):
      thisInput = inbox[i]
      if i == 0 or thisInput != lastInput: # always draw first segment
        thisSegment = self.makeSegment(thisInput)
        segments.append(thisSegment)
        segmentLength.append(1)
      elif thisInput == lastInput:
        segmentLength[len(segmentLength)-1] = segmentLength[len(segmentLength)-1] + 1
      lastInput = thisInput
    stepAcc = 0
    for i in range(0,len(segments)):
      print(segmentLength[i], "x", segments[i])
      segments[i].config(width=4*segmentLength[i])
      segments[i].grid(row = self.row, column = stepAcc, columnspan = segmentLength[i])
      stepAcc = stepAcc + segmentLength[i]

class timelineControls():
  root = None
  buttons = {}
  def __init__(self, root):
    self.root = root
    superframe = tk.LabelFrame(root, text = "Controls", height=120, relief = tk.SUNKEN, borderwidth = 2)
    self.superframe = superframe
    self.buttons["stop"] = tk.Button(superframe, text = "HALT")
    self.buttons["run"] = tk.Button(superframe, text = "RUN")
    self.buttons["step"] = tk.Button(superframe, text = "STEP")
  def packButtons(self):
    self.buttons["stop"].grid(row = 0, column = 0)
    self.buttons["run"].grid(row = 0, column = 1)
    self.buttons["step"].grid(row = 0, column = 2)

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
    self.visualFrame = tk.LabelFrame(superframe, text = "Visualiser", relief = tk.RIDGE, borderwidth = 2)
    self.visual = tk.Canvas(self.visualFrame, height=90, width=120)
    self.visual.pack(fill = "both", pady = 3)
    self.bars.grid(row = 0, column = 1)
    self.visualFrame.grid(row = 0, column = 2, sticky = "e")
    superframe.columnconfigure(0, minsize=32)
    superframe.columnconfigure(1, minsize=32)
    superframe.columnconfigure(2, minsize=32)
    #superframe.rowconfigure(0, weight=1, minsize=60)
    #self.scrollbar = tk.Scrollbar(self.superframe)
    #self.scrollbar.pack()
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
  def populate(self, rang, inbox, outbox, pins = list()):
    pass
  def clear(self):
    pass

class adjuster():
  root = None
  #superframe = rk.LabelFrame()
  def __init__(self, root):
    self.root = root
    self.superframe = tk.LabelFrame(root, text="Configure", width=120, relief = tk.SUNKEN, borderwidth = 5)
    self.topicFrame = tk.LabelFrame(self.superframe, text="Selection", height=90, width=120, relief = tk.RIDGE, borderwidth = 2)
    self.topicFrame.grid(row = 0, column = 0)
    self.topic = tk.Canvas(self.topicFrame, width=120, height=90)
    self.topic.pack(fill = "x", pady = 3)
    self.modeLabel = tk.Label(self.superframe, text="Click a state or transition to edit!")
    self.modeLabel.grid(row = 1, column = 0)
    #self.superframe.rowconfigure(0, weight=2, minsize=50)
    #self.superframe.rowconfigure(1, weight=1, minsize=15)
    print("Adjuster object initialised!")

  
