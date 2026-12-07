from itertools import batched

instructions = list()

with open("testinput.txt", "r", encoding="utf-8") as file:
  for line in file:
    instruction = line.strip()
    instructions.append(instruction)
    

print(instructions)


def count_instructions(row):
  unique_chars = set(row)
  # if only has ? or just 1 specified letter, only 1 instruction
  if len(unique_chars) == 1 and "?" in unique_chars:
    return 1
  elif len(unique_chars) == 2 and "?" in unique_chars:
    return 1
  else:
    group_indices(row)
      

def group_indices(row):
  length = len(row)
  for L in range(1, length-1):
    chars = list()
    for index in range(0, length-1):
      if index % L == 0:
        # print(f"{index} is equally divisible by {L}. adding {row[index]} to chars array at repeating index")
        chars.append(row[index])
    print(f"the characters at repeating length {L} are {chars}")
    if len(set(chars)) == 1:
      # we need to check for same Length at other indices
      print(f"we found a repeating character at every {L} steps")
      break

    
    


def find_repeating_units(s: str) -> str | None:
  n = len(s)
  print(f"finding repeating units in {s}, of length {n}")
  for size in range(1, n//2 + 1):
    # check if all chunks of "size" are identical
    print(f"checking substring of size {size}")
    batches = batched(s, size)
    print(list(batches))
    if len(set(batches)) == 1:
      return s[:size]
      
  return None


for r in instructions:
  print(count_instructions(r))

    
