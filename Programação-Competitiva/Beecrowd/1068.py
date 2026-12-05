import sys

linhas = sys.stdin.read().splitlines()

for l in linhas:
  cont = 0
  for d in l:
    if d == ("("):
      cont += 1
    elif d == (")"):
      cont -= 1
  
    if cont < 0:
      break
      
  if cont == 0:
    print("correct")
  else:
    print("incorrect")