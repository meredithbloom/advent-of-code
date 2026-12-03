import collections

base_program = "roygbv"

test1 = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"

full_string1 = base_program*len(test1)

test2 = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"

waypoint_count = dict(collections.Counter(test2))

def reorder(directions):
  backwards = ["r", "v", "b", "g", "y", "o"]
  # recreating string
  new_string = ""

  for letter in backwards:
    count = waypoint_count.get(letter, 0)
    print(f"{letter} appears {count} times in the original instructions")
    if count > 0:
      new_string += letter*count

  return new_string


directions = reorder(test2)
print(directions)

def count_total_steps(directions):
  total_step_count = 0
  master_index = 0
  direction_step = 0
  interval_step_count = 0

  # iterating through full string
  for waypoint in full_string1:
    # print(f"current location is {waypoint}")
    # if current location matches desired waypoint 
    if waypoint == directions[direction_step] and master_index != 0:
      # print(f"Current location is {waypoint}, matches current target {test1[direction_step]}")
      # add number of steps taken since last waypoint
      # print(f"we have taken {interval_step_count} steps since last location")
      total_step_count += interval_step_count
      # print(f"We have now taken {total_step_count} total steps")
      # reset number of steps taken since last waypoint
      interval_step_count = 1
      # moving to next step in instructions
      direction_step += 1
    else: 
      # increment number of steps taken since last waypoint
      interval_step_count += 1
    # no matter what, we want to increment master_index since that is tracking our place in the full string
    master_index += 1
    if direction_step == len(test2):
      break
      
  print(total_step_count)
  return total_step_count

count_total_steps(directions)