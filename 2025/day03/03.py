import sys

def main():
  if len(sys.argv) <= 1:
    print("ERROR: Missing input file name.\nUsage: python3 03.py <file.in>")
  else:
    inputFilename = sys.argv[1]
    
    banks = parseFile(inputFilename)

    print(f"-=-=-=-=-=- Input file: '{inputFilename}' -=-=-=-=-=-")
    print(f"--- ANSWER PART 1: [{solvePart1(banks)}] ---")
    # print(f"--- ANSWER PART 2: [{solvePart2(banks)}] ---")

def solvePart1(banks):
  totalJoltage = 0
  
  for b in banks:
    print(b)
    
    L = R = LPtr = 0
    
    # find L
    for i, n in enumerate(b):
      
      if int(n) > L: # found LARGEST so far
        if i == len(b) - 1: # LARGEST is last
          # print("largest is last... making R<-L")
          R = int(n) # make largest as right (R) digit
          # print(f"L={L}, R={R}, LPtr={LPtr}")
          break
        
        L = int(n)
        LPtr = i
      
      # print(f"L={L}, R={R}, LPtr={i}")
      
    if R == 0: # R digit not yet found
      # find R - go through all digits AFTER max digit
      for j in range(LPtr + 1, len(b)):
        R = max(int(b[j]), R)
        # print(f"R", R)
    
    # if R != 0:
    #   totalJoltage += (L * 10) + R
    #   break
    print(f"max={L}{R}")
    totalJoltage += (L * 10) + R


    
    # firstMax = int(b[0])
    # secondMax = int(b[1])
    # currMax = 0
    
    # for secondIndex,n in enumerate(b):
    #   if secondIndex == 0:
    #     print(firstMax, f"< firstMax")
    #     print(secondMax, f"< secondMax //")
    #     continue # skip first item bc `secondIndex` tracks second max until end
      
    #   if int(n) > firstMax:
    #     secondMax = firstMax
    #     firstMax = int(n)
    #     print(n, f"< n, firstMax | {secondMax} < secondMax")
        
    #     # if i == len(b) - 1:
    #     #   firstMax
    #   else:
    #     print(n, "< n")
      
      # ------
      
      # firstMax = [0, -1] # [value, index]
      # secondMax = [0, -1] # [value, index]
      # if intN > firstMax[0]:
      #   if i == len(b) - 1:
      #     print(i, n, f" << biggest at end (second biggest = {firstMax[0]})")
      #     print('biggest at end')
      #     firstMax[0] = secondMax[0]
      #     secondMax[0] = intN
      #   else:
      #     print(i, n, f" < new biggest (second biggest = {firstMax[0]})")
      #     secondMax[0] = firstMax[0]
      #     firstMax[0] = intN
      # else:
      #   print(i, n)

      # currMax = (firstMax * 10) + secondMax
    
    # totalJoltage += (firstMax[0] * 10) + secondMax[0]
    # print(f"max = {currMax}")
  
    # totalJoltage += (firstMax * 10) + secondMax
  return totalJoltage

def solvePart2(banks):
  pass

def parseFile(inputFilename):
  lines = []
  
  with open(inputFilename, "r") as file:
    # lines.append(file.readline().spl)
    lines = [l.rstrip() for l in file]
  
  return lines

if __name__ == "__main__":
  main()
