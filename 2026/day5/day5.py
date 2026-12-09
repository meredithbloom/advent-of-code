import re

buttons = list()

with open("testinput.txt", "r", encoding="utf-8") as file:
  for line in file:
    buttons = line.split(" ")

print(buttons)

def bksp(num):
  stringified = str(num)
  if len(stringified) == 1:
    return 0
  else:
    return int(stringified[:-1])
  
# do I even need this since the native python function for this is already called "oct"?
def octal(num):
  return oct(num)


def replace(num, val1, val2):
  stringified = str(num)
  replaced = str()
  for i in range((len(stringified))):
    if stringified[i] == str(val1):
      replaced += str(val2)
    else:
      replaced += str(stringified[i])
  return int(replaced)


def plain(num, val):
  stringified = str(num)
  if len(stringified) == "0":
    return val
  else:
    stringified += str(val)
    return int(stringified)



print(replace(101,1,8))
print(plain(9, 9))