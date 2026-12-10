import tkinter as tk
import tkinter.ttk as ttk
from util import *
from stampUtil import *
import stampDictionary

from mechParts import *
from uiParts import *


#

def nop():
  ''' no operation'''
  pass


root = tk.Tk()
root.geometry('720x540')
root.minsize(600,400)
root.title("PLEease")
#monospaceFont = ("Courier", 10, "normal")

o_machine = None
#frame = tk.Frame(root, width = 300, height = 400)
#frame.pack()



class bigScreen():
  superframe = tk.Frame()
  canvas = tk.Canvas()
  width = 400
  height = 400
  toolMode = 0
  # 0: select item
  # 1: add item
  graphicsElements = []
  # list of canvas element IDs
  highlightElements = [-1]
  # canvas element ids again
  debugElements = []
  # list of stamp / doodle objects
  stampElements = []
  # list of stamps
  def __init__(self, frame, width, height):
    self.superframe = tk.Frame(frame)
    self.canvas=tk.Canvas(self.superframe, width = width, height = height, bg='#ffffff')
    self.width = width
    self.height = height
    self.canvas.bind("<Button-1>", self.event_click)
    self.canvas.bind("<Button-2>", self.event_rclick)
    self.canvas.pack()
    # menu elements
  def clear(self):
    for i in range(len(self.graphicsElements)):
      self.canvas.delete(self.graphicsElements[i])
    for i in range(len(self.debugElements)):
      self.canvas.delete(self.debugElements[i])
      
  def drawStamps(self):
    for h in range(len(self.stampElements)):
      thisStamp = self.stampElements[h]
      thisStampOutput = thisStamp.draw(self.canvas)
      for i in range(len(thisStampOutput)):
        self.graphicsElements.append(thisStampOutput[i])

  def refresh(self):
    self.clear()
    self.drawStamps()
  def drawLine(self, startPoint, endPoint,
               color = 'black', weight = 2,
               highlight = False, highlightColor = 'red', highlightWeight = 4):
    if highlight:
      self.graphicsElements.append(self.canvas.create_line(
        startPoint.x,startPoint.y,endPoint.x,endPoint.y,
        fill = color, width = highlightWeight))
      self.graphicsElements.append(self.canvas.create_line(
        startPoint.x,startPoint.y,endPoint.x,endPoint.y,
        fill = highlightColor, width = weight))
    else:
      thisLine = self.canvas.create_line(startPoint.x,startPoint.y,endPoint.x,endPoint.y,
                                       fill = color, width = weight)
      self.graphicsElements.append(thisLine)
      
    #print("line drawn from ",startPoint,' to ',endPoint)
  def pack(self, padx = 0, pady = 0, side = tk.TOP):
    self.canvas.pack(padx = padx, pady = pady, side = side)
  def addElement(self, glyph):
    self.stampElements.append(glyph)
  def newStamp(self, **args):
    tempStamp = stamp(vec2(0,0))
    for argKey, argVal in args.items():
      if argKey == 'x': tempStamp.position = vec2(argVal, tempGlyph.position.y)
      elif argKey == 'y': tempStamp.position = vec2(tempGlyph.position.x, argVal)
      elif argKey == 'position': tempStamp.position = argVal
      elif argKey == 'rotation': tempStamp.rotation = argVal
    self.stampElements.append(tempStamp)
    return tempStamp
      
  # EVENTS
  # replace with Tablet class methods
  def step(self, tick = 0):
    #main step code
    #propPanel.react_editXY()
    self.refresh()
    root.after(1000, lambda: self.step(tick + 1))




  def event_click(self, event):
    print("click detected!", event)
    self.refresh()
  def event_drag(self):
    pass
  def event_rclick(self):
    pass
  def event_rdrag(self):
    pass

  def func_setToolSelect(self):
    print("Selection tool")
    self.toolMode = 0
  def func_setToolStamp(self):
    print("Stamp tool")
    self.toolMode = 1
  def func_setToolBeep(self):
    print("Selection tool")
    self.toolMode = -1

frameProperties = tk.LabelFrame(root, width = 120, text = 'Properties')
frameProperties.pack(side = tk.RIGHT, anchor = 'ne')

panelCanvas = tk.LabelFrame(root, text = 'Tablet')
panelCanvas.pack(side = tk.TOP, anchor = 'nw')


topMenuElements = []
topMenu = tk.Menu(root, relief = tk.RAISED)


def setupMenu():
  
  menuFile = tk.Menu(topMenu)
  topMenu.add_cascade(label = 'File', menu = menuFile)
  menuFile.add_command(label = "New Tablet", command = nop, accelerator = 'Ctrl+N', underline=0)
  
  menuEdit = tk.Menu(topMenu)
  topMenu.add_cascade(label = 'Edit', menu = menuEdit)
  menuEdit.add_command(label = "Undo", command = nop)
  menuEdit.add_command(label = "Redo", command = nop)
  
  menuTools = tk.Menu(topMenu)
  topMenu.add_cascade(label = 'Tools', menu = menuTools)
  menuTools.add_command(label = "Select", command = theScreen.func_setToolSelect, accelerator = '1')
  menuTools.add_command(label = "Stamp", command = theScreen.func_setToolStamp, accelerator = '2')
  
  root.config(menu = topMenu)

def newDefaultGlyph():
  pass

theScreen = bigScreen(panelCanvas, 512, 512)
theScreen.pack(8,0)
setupMenu()
tabletButtons = tk.Frame(panelCanvas)
tabletButtons.pack(pady = 4, padx = 8, side = tk.BOTTOM, anchor = 'w')
tabletButtonTest = tk.Button(tabletButtons, text = 'Force Update', command = theScreen.refresh)
tabletButtonTest.pack()

def otherInput(event):
  print("other input!")



o_board = bigScreen(root,400,400)
o_timeline = timeline(root)
o_adjust = adjuster(root)
o_board.superframe.grid(row = 0, column = 0, columnspan = 1, sticky = "nw")
o_adjust.superframe.grid(row = 0, column = 1, sticky = "ne")
o_timeline.superframe.grid(row = 1, column = 0, columnspan = 3, sticky = "s")
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=0)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=0)

o_timeline.testPop()
o_board.clear()
o_board.drawStateCircle(mechState("TEST"),vec2(60,60))





def main():
  theScreen.clear()
  theScreen.refresh()
  temi = theScreen.newStamp(position = vec2(100,100), rotation = 0, scale = 5)
  temi.setScale(2)
  #temi.append([vec2(-25,5),vec2(5,5),vec2(5,-5),vec2(-5,-5)], fill = 1)
  #temi.append([vec2(-6,25),vec2(-6,30),vec2(6,30)], fill = 1)
  temi.loadStamp('Open')
  #temi.clear()  #print(theScreen.listTabletElements())
  theScreen.step()
  root.mainloop()
  quit
main()
