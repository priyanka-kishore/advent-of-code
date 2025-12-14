import math as Math
import sys

def main():
  if len(sys.argv) <= 1:
    print("ERROR: Missing input file name.\nUsage: python3 01.py <file.in>")
  else:
    inputFilename = sys.argv[1]
    print(f"Answers for file '{inputFilename}'")
    answerPart1 = solve(inputFilename, True) # part 1
    print(f"[Part 1: PASSWORD = {answerPart1}]")
    answerPart2 = solve(inputFilename, False) # part 2
    print(f"[Part 2: PASSWORD = {answerPart2}]")

  
def processLine(line):
  rotation = line[:1]       # parse first character of string
  distance = int(line[1:])  # number(rest of string)
  return rotation, distance

def solve(inputFilename, countOnlyZero):
  dial = 50
  count = 0
  
  file = open(inputFilename, 'r', encoding="utf-8")
  for line in file:
    rotation, distance = processLine(line)
    
    if rotation == 'R':
      d = dial + distance

      # part 1
      if countOnlyZero:
        if d % 100 == 0:
          count += 1
      # part 2
      else:
        count += Math.floor(d/100)

    else:
      d = dial - distance

      # part 1
      if countOnlyZero:
        if d % 100 == 0:
          count += 1
      # part 2
      else:
        if d < 0:
          count += Math.ceil(abs(d/100))
    
    dial = d % 100
    # print(f"At dial={prevDial}\t{rotation}{distance}\t=> Now dial={dial}\tand count zero={count}")
  
  file.close()
  return count

if __name__ == "__main__":
  main()
