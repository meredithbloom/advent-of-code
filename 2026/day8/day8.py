
stripped = list()
seed = str()
pass_start_index = 0
pass_length = 0

with open("testinput.txt", "r", encoding="utf-8") as file:
  for line in file:
    value = line.split(":")[1].strip()
    stripped.append(value)
    
seed, pass_start_index, pass_length = stripped[0], int(stripped[1]), int(stripped[2])    

print(stripped)


def create_full_string(seed_string, pass_start, length):
  full_length = int(pass_start) + int(length)
  print(full_length)
  current_length = 0
  output_string = seed_string
  for N in range(1, full_length):
    # print(f"step {N}")
    if current_length >= full_length:
      break
    to_reverse = output_string[N-1:N+N-1]
    # print(to_reverse)
    reversed_string = to_reverse[::-1]
    # print(reversed_string)
    output_string += reversed_string
    current_length = len(output_string)
    # print(f"{output_string} has length {len(output_string)}")
  return output_string

full_pass_context = create_full_string(seed, pass_start_index, pass_length)
    
print(full_pass_context[pass_start_index-1:pass_start_index+pass_length-1])
  