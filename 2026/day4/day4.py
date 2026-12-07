from itertools import batched

instructions = list()
one_barcode = str()

with open("testinput.txt", "r", encoding="utf-8") as file:
  for line in file:
    instruction = line.strip()
    one_barcode+=instruction
    instructions.append(instruction)
    

print(instructions)

print(one_barcode)

def count_instructions(row: str) -> int:
  print(min_instructions(row))
  return min_instructions(row)
      

def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for length in range(1, n + 1):
        # Check every offset in the repeating cycle
        if all(len(set(barcode[i::length]) - {'?'}) <= 1 for i in range(length)):
            # print(f"checking every offset of length {length}")
            return length
    # print(n)

min_count = 0
for r in instructions:
  min_count += count_instructions(r)
  
print(min_instructions(one_barcode))

# print(min_count)
    
