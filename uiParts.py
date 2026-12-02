import tkinter as tk
#from util import *

class board():
  root = None
  #superframe = tk.LabelFrame()
  #canvas = tk.Canvas()
  def __init__(self, root):
    self.root = root
    self.superframe = tk.LabelFrame(root, text = "Board", relief = tk.SUNKEN, borderwidth = 5)
    self.canvas = tk.Canvas(self.superframe)
    self.canvas.pack()
    print("Board object initialised!")
  def clear(self):
    pass

class timestrip():
  root = None
  def __init__(self, root):
    self.root = root
    superframe = tk.Frame(root, height=30, width = 500)
    self.superframe = superframe
    self.testLabel = tk.Label(superframe, text = "test")
    self.testLabel.pack()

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
    self.bars = tk.LabelFrame(superframe)
    self.visualFrame = tk.LabelFrame(superframe, text = "Visualiser", relief = tk.RIDGE, borderwidth = 2)
    self.visual = tk.Canvas(self.visualFrame, height=90, width=120)
    self.visual.pack(fill = "both", pady = 3)
    self.bars.grid(row = 0, column = 1)
    self.visualFrame.grid(row = 0, column = 2, sticky = "e")
    superframe.columnconfigure(0, minsize=80)
    superframe.columnconfigure(1, minsize=350)
    superframe.columnconfigure(2, minsize=120)
    #superframe.rowconfigure(0, weight=1, minsize=60)
    #self.scrollbar = tk.Scrollbar(self.superframe)
    #self.scrollbar.pack()
    print("Timeline object initialised!")
  def testPop(self):
    self.strips = list()
    for i in range(0,3):
      self.strips.append(timestrip(self.bars))
      self.strips[i].superframe.pack()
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

  
