from util import *
import tkinter as tk
import stampDictionary
class stamp():
  """ item on a canvas. keeps track of location, rotation, color, shape etc."""

  shapes = []
  shapeFills = []
  position = vec2(0,0)
  rotation = 0
  scale = 1
  boundingBox = [vec2(0,0), vec2(0,0)]
  fillColor = '#808080'
  outlineColor = '#000000'
  def __init__(self, position = vec2(0,0), rotation = 0):
    self.shapes = []
    self.shapeFills = []
    self.shapeNames = []
    self.boundingBox = [vec2(0,0), vec2(0,0)]
    self.position = position
    self.rotation = rotation
    self.scale = 1
  def setScale(self, newScale):
    self.scale = newScale
  def calcBoundingBox(self):
    boundingBox = [vec2(0,0), vec2(0,0)]
    for v in range(len(self.shapes)):
      #print(v, self.shapes[v])
      for w in self.shapes[v]:
        #print(w)
        boundingBox[0].x = min(boundingBox[0].x, w.x)
        boundingBox[0].y = min(boundingBox[0].y, w.y)
        boundingBox[1].x = max(boundingBox[1].x, w.x)
        boundingBox[1].y = max(boundingBox[1].y, w.y)
    print('bounding box: ',boundingBox[0], boundingBox[1])

  def clear(self):
    self.shapes = []
    self.shapeFills = []
    self.shapeNames = []
    self.boundingBox = [vec2(0,0), vec2(0,0)]
    
  def append(self, newShape, name = 'customShape', fill = 1):
    if type(newShape) == list:
      shapeIndex = len(self.shapes)
      self.shapes.append([])
      #self.shapes[shapeIndex] = []
      self.shapeFills.append(fill)
      for i in range(len(newShape)):
        if type(newShape[i]) != vec2:
          raise TypeError("element " + str(i) + " in shape list was '" + str(type(newShape[i])) + "', not vec2")
        self.shapes[shapeIndex].append(newShape[i])
      #print(self.shapes)
      self.calcBoundingBox()
      return shapeIndex
    else:
      raise TypeError("list expected, got '" + str(type(newShape)) + "'")
      return -1
  def loadStamp(self, stampName):
    print('loading stamp', stampName)
    dictToSearch = stampDictionary.symbols
    if stampName in dictToSearch.keys():
      thisStamp = dictToSearch[stampName]
      for i in range(len(thisStamp) + 0): # iterate over list of sub-shapes
        tmpCoords = []
        thisFill = thisStamp[i][0]
        for j in range(len(thisStamp[i])-1): # iterate of shape, ignoring fill value
          tmpCoords.append(thisStamp[i][j+1])
        print('  loaded sub-shape ', i, ':',*tmpCoords)
        self.append(tmpCoords, name = stampName, fill = thisFill)
  def readShape(self, index) -> list:
    outputList = []
    for i in range(len(self.shapes[index])):
      outputList[i] = (self.shapes[index][i]*self.scale).rotated(self.rotation) + self.position
    return outputList
  def readBoundingBox(self) -> list:
    outputList = [
      vec2(self.boundingBox[0].x,self.boundingBox[0].y),
      vec2(self.boundingBox[1].x,self.boundingBox[0].y),
      vec2(self.boundingBox[1].x,self.boundingBox[1].y),
      vec2(self.boundingBox[0].x,self.boundingBox[1].y)]
    for i in range(len(outputList)):
      outputList[i] = outputList[i].rotated(self.rotation) + self.position
    return outputList
  
  def draw(self, canvas, ofset = vec2(0,0), fillOverride = -99, bgColor = '#ffffff'):
    #print('DRAWING STAMP AT ', self.position)
    #print(self.scale)
    fillColor = self.fillColor
    outlineColor = self.outlineColor
    outputIDs = []
    for i in range(len(self.shapes)):
      outputIDs.append(0)
      tmpCoordList = []
      for v in self.shapes[i]:
        tmpCoord = (v.rotated(self.rotation)* self.scale ) + self.position
        tmpCoordList.append(tmpCoord.x)
        tmpCoordList.append(tmpCoord.y)
      thisFill = self.fillColor
      if self.shapeFills[i] == 0:
        thisFill = ''
      elif self.shapeFills[i] < 0:
        thisFill = bgColor
        #print(*tmpCoordList)
      outputIDs[i] = canvas.create_polygon(*tmpCoordList,
          fill = thisFill, outline = outlineColor)
    return outputIDs






def testArgsAsKwarg(*args, **kwargs):
  print('  received args: ' + str(args))
  print('  number of args:' + str(len(args)))
  print('  received kwargs: ' + str(kwargs))
  print('  number of kwargs:' + str(len(kwargs)))

#rint('EXAMPLE 3')
#testArgsAsKwarg( *['arg 0','arg 1','arg 2'] )

#testStamp = stamp(vec2(1,1),0)
#testStamp.append([vec2(-5,5),vec2(5,5),vec2(5,-5),vec2(-5,-5)])
#testStamp.drawStamp({})

