from util import *

symbols = {'Nil':[[]],
           'Test':[[1, vec2(10,0), vec2(0,10), vec2(-10,0), vec2(0,-10)]],
           'Open':[[1, vec2(-12,0),vec2(-8,8),vec2(0,12),vec2(8,8),vec2(12,0),vec2(-12,0)],[-1, vec2(0,-12),vec2(4,-8),vec2(0,-4),vec2(-4,-8)]],
           'Flat':[[1, vec2(-12,0),vec2(-8,8),vec2(0,12),vec2(8,8),vec2(12,0),vec2(-12,0)]]
               }
symbolKeys = []
for k in symbols.keys():
  symbolKeys.append(k)
symbolKeys.sort()

def getSymbol(elementType, symbol):
  """ return the table of poly / line directions, unaltered """
  if symbol in symbols:
    return symbols[symbol]
  return [[]]

print('Stamp Dictionary loaded!')
