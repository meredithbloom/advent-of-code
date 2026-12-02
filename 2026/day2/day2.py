base_program = "roygbv"

test1 = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"

full_string = base_program*len(test1)

print(full_string)

total_step_count = 0
master_index = 0
direction_step = 0
interval_step_count = 0

# iterating through full string
for waypoint in full_string:
  print(f"current location is {waypoint}")
  # if current location matches desired waypoint 
  if waypoint == test1[direction_step] and master_index != 0:
    print(f"Current location is {waypoint}, matches current target {test1[direction_step]}")
    # add number of steps taken since last waypoint
    print(f"we have taken {interval_step_count} steps since last location")
    total_step_count += interval_step_count
    print(f"We have now taken {total_step_count} total steps")
    # reset number of steps taken since last waypoint
    interval_step_count = 1
    # moving to next step in instructions
    direction_step += 1
  else: 
    # increment number of steps taken since last waypoint
    interval_step_count += 1
  # no matter what, we want to increment master_index since that is tracking our place in the full string
  master_index += 1
  if direction_step == len(test1):
    break
    
print(total_step_count)

# edge case is if first instruction IS red, we do not want to treat the starting point as the first waypoint, we want to find the NEXT r