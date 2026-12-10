#utilities not directly related to ArcSignLang

import math


class vec2():
  """Simple implementation of a 2D vector"""
  x = 0.0
  y = 0.0
  def __init__(self, x, y):
    self.x = x
    self.y = y
  def length(self):
    """Returns the length of this vector"""
    return math.sqrt(x*x + y*y)
  def angle(self):
    """Returns the angle of this vector from (1,0), in radians"""
    return math.atan2(self.y,self.x)
  def angle_deg(self):
    """Returns the angle of this vector from (1,0), in degrees"""
    return math.degrees(math.atan2(self.y,self.x))
  def normalized(self):
    """Returns this vector, scaled to the length is 1."""
    return vec2(self.x/self.length,self.y/self.length)
  def rotated(self, angle):
    """ Returns this vector, rotated by angle radians"""
    #angleRadians = math.radians(-angle)
    return vec2(self.x * math.cos(angle) - self.y * math.sin(angle),
                self.y * math.cos(angle) + self.x * math.sin(angle))
  def rotated_deg(self, angle):
    """ Returns this vector, rotated by angle degrees"""
    angle = math.radians(angle)
    return vec2(self.x * math.cos(angle) - self.y * math.sin(angle),
                self.y * math.cos(angle) + self.x * math.sin(angle))
  
  # overloads
  def __len__(self):
    return int(self.length())
  def __str__(self):
    return("("+ str(self.x) + ", " + str(self.y) + ")")
  def __repr__(self):
    return("("+ str(self.x) + ", " + str(self.y) + ")")
  def __print__(self):
    return("("+ str(self.x) + ", " + str(self.y) + ")")
  def __add__(self, other):
    if type(other) == vec2:
      return vec2(self.x + other.x, self.y + other.y)
    elif (type(other) == 'int' or type(other) == 'float'):
      newX = self.x + (math.cos(math.atan2(y,x)) * other.x)
      newy = self.y + (math.sin(math.atan2(y,x)) * other.y)
      return vec2(newX, newY)
    else:
      return vec2(0,0)
  def __sub__(self, other):
    if type((other) == 'vec2'):
      return vec2(self.x - other.x, self.y - other.y)
    elif (type(other) == 'int' or type(other) == 'float'):
      newX = self.x - (math.cos(math.atan2(y,x)) * other.x)
      newy = self.y - (math.sin(math.atan2(y,x)) * other.y)
      return vec2(newX, newY)
    else:
      return vec2(0,0)
  def __mul__(self, other):    
    if type(other) == vec2:
      return vec2(self.x * other.x, self.y * other.y)
    elif (type(other) == int or type(other) == float):
      return vec2(self.x * other, self.y * other)
    else:
      return vec2(0,0)
  def rotateAll(targetList, angle):
    """ Rotates all vectors in the list by the given angle """
    for item in range(len(targetList)):
      if type(targetList[item]) == 'vec2':
        targetList[item] = targetList[item].rotated(angle)
