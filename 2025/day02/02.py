import sys

def main():
  if len(sys.argv) <= 1:
    print("ERROR: Missing input file name.\nUsage: python3 02.py <file.in>")
  else:
    inputFilename = sys.argv[1]
    ranges = parseRanges(inputFilename)
    print(f"-=-=-=-=-=- Input file: '{inputFilename}' -=-=-=-=-=-")
    print(f"--- ANSWER PART 1: [{solvePart1(inputFilename, ranges)}] ---")
    print(f"--- ANSWER PART 2: [{solvePart2(inputFilename, ranges)}] ---")

def solvePart1(inputFilename, ranges):
  sumOfInvalidIDs = 0
  
  for currRange in ranges:
    for i in range(currRange[0], currRange[1] + 1):
      if len(str(i)) % 2 == 0:
        halfLength = len(str(i)) // 2
        firstHalf = str(i)[:halfLength]
        secondHalf = str(i)[halfLength:]
        
        if firstHalf == secondHalf:
          sumOfInvalidIDs += i
  
  return sumOfInvalidIDs

def solvePart2(inputFilename, ranges):
  sumOfInvalidIDs = 0
  
  for currRange in ranges:
    for currNum in range(currRange[0], currRange[1] + 1):
      # get all indices where the char matches the FIRST char in the curr number
      # we care about these because substrings MUST start with this char!
      # ex: currNum = [8]2[8][8][8]2[8][8]
      currNumStr = str(currNum)
      allIndicesOfStartingChar = findAllIndicesOfStartingChar(currNumStr)
      
      # test all possible substrings that start with the FIRST char in the curr number
      for i in allIndicesOfStartingChar:
        targetRepeatingSubString = currNumStr[:i]
        
        # look through entire curr number for that substring from start until end
        # if any substring does NOT match this target, then skip this target
        # ex: if target = "82", break up the currNum like so: 82|88|82|87 and check for matches
        matchesTarget = True
        for j in range(len(currNumStr) // i):
          start = j * i
          end = start + i # note - i is also inherently the length of the target substring
          currSubstring = currNumStr[start:start + i]
          
          if currSubstring != targetRepeatingSubString:
            matchesTarget = False
            break
        
        if matchesTarget is True:
          sumOfInvalidIDs += currNum
          break
  
  return sumOfInvalidIDs

def findAllIndicesOfStartingChar(currNumStr):
  startingChar = currNumStr[0]
  
  indices = []
  for (i, c) in enumerate(currNumStr):
    if c == startingChar and i != 0 and len(currNumStr) % i == 0:
      indices.append(i)
  
  return indices

def parseRanges(inputFilename):
  ranges = [] # [[11,22],[95,115],[998,1012],...]
  
  # note - "with" syntax handles closing of the file!
  with open(inputFilename, "r") as file:
    for r in file.read().split(','):
      ranges.append([int(item) for item in r.split('-')])
  
  return ranges

if __name__ == "__main__":
  main()
