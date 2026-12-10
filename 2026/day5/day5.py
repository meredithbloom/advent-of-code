import re, itertools, collections

buttons = list()

with open("input.txt", "r", encoding="utf-8") as file:
  for line in file:
    buttons = line.split()

def clean_buttons(buts):
  cleaned_buttons = list()
  to_remove = "[]"
  clean = str.maketrans("","", to_remove)
  for button in buts:
    cleaned_button = button.translate(clean)
    cleaned_buttons.append(cleaned_button)
  return cleaned_buttons


def bksp(num):
  stringified = str(num)
  if len(stringified) == 1:
    return 0
  else:
    return int(stringified[:-1])
  
# do I even need this since the native python function for this is already called "oct"?
def octal(num):
  return int(oct(num)[2:])


def replace(num, val1, val2):
  return int(str(num).replace(str(val1), str(val2)))


def plain(num, val):
  return int(str(num) + str(val))

# print(replace(101,1,8))
# print(plain(9, 9))

def identify_starting_buttons(buts):
  starting_buttons = list()
  base_num = r'\d+'
  base_replace = r'0->\d+'
  for button in buts:
    if re.fullmatch(base_num, button) or re.fullmatch(base_replace, button):
      starting_buttons.append(button)
  return starting_buttons

def generate_combinations(buts, valid_starting):
  all_combos = list()
  for i in range(3, 0, -1):
    all_combos += list(itertools.product(buts, repeat=i))
  cleaned_combos = list()
  for combo in list(all_combos):
    if combo[0] in valid_starting:
      # print(f"first button is valid start: {combo[0]}")
      cleaned_combos.append(combo)
  return cleaned_combos
  
def identify_type(buts):
  single = r'\d+'
  mult = r'\*\d+'
  div = r'\/\d+'
  octal = r'oct'
  back = r'bksp'
  repl = r'\d+->\d+'
  types = [(single, "single"), (mult, "mult"), (div, "div"), (octal, "octal"), (back, "back"), (repl, "repl")]
  for type in types:
    if (re.fullmatch(type[0], buts)):
      return type[1]
    

def route_method(type, cur_num, button_str):
  match type:
    case "single":
      return plain(cur_num, int(button_str))
    case "mult":
      return cur_num*int(button_str[1:])
    case "div":
      return cur_num // int(button_str[1:])
    case "octal":
      return octal(cur_num)
    case "back":
      return bksp(cur_num)
    case "repl":
      val1, val2 = button_str.split("->")
      return replace(cur_num, val1, val2)
    case _:
      return cur_num
    

def calc_instructions(steps):
  outcome = 0
  for step in steps:
    # print(f'current step is {step}')
    starting_val = outcome
    button_type = identify_type(step)
    next_val = route_method(button_type, outcome, step)
    # print(f'next value is {next_val}')
    if (len(str(next_val)) > 4):
      outcome = starting_val
      continue
    outcome = next_val
    # print(f"current outcome is {outcome}")
  # print(steps, outcome)
  return outcome

# print(calc_instructions(('4096', '*2', '*2')))

def find_reachable_outcomes(buts):
  visited = {0}
  pending = collections.deque([0])
  print(pending)
  
  while pending:
    current = pending.popleft()
    for button in buts:
      button_type = identify_type(button)
      next_val = route_method(button_type, current, button)
      
      if not 0 <= next_val <= 9999:
        continue
      if next_val in visited:
        continue
      
      visited.add(next_val)
      pending.append(next_val)
  return visited


buttons = clean_buttons(buttons)
starting_buttons = identify_starting_buttons(buttons)
# print(starting_buttons)
button_combos = generate_combinations(buttons, starting_buttons)
# print(set(button_combos))
# print(len(button_combos))


# outcomes = list()

# for b_c in button_combos:
#   o = calc_instructions(b_c)
#   outcomes.append(o)


outcomes = find_reachable_outcomes(buttons)

# print(set(outcomes))
# reduced = set(outcomes)
# print(sorted(outcomes))
print(sum(outcomes))
