def main():
  while True:
    number= int(input("Height:"))
    if number >= 1 and number <= 8:
      break
  mario(number)

def mario(n):
  for i in range(n):
    for j in range(n - i - 1):
      print(" ", end="")
    for k in range(i + 1):
      print("#", end="")
    print()    

main()