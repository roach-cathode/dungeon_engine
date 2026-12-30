# room array structure:
# room_name = [noon, 3:00, 6:00, 9:00]
# index locations will be used later to refer to other arrays with the structure corresponding to a clock overlaid on the room.
# example:
"""
layout of room:
 -12:00-
|       |
9:00   3:00
|       |
 -6:00--

index position of array:
 ---0---
|       |
3       1
|       |
 ---2---
"""
# each entry is an array with the object and where it goes
#   examples:
#   "D5" is a door leading to room 5
#   "C1" is a chest leading to treature item 1
#   "M3" is monster number 3
#   "P2" is person number 2
#   "E0" is entrance number 0 (the origin entrance to the dungeon)
# additional arrays will be added to support the main one
# structure is based on the following map:

# begin map
"""
         ------- -------
        |   P   |   C   |
        |   4   |   2   |
        |       |       |
 ------- ---D--- ---D--- -------
|       |       |   M   |       |
|   3   D   0   D   1   H   5   |
|       |       |       |       |
 ------- ---E--- ------- -------
"""
# end map

# room door map. B denotes a blank wall, D denotes a door with the number after the : being the room it leads to. L means a locked door.

rooms = [
["D:4", "D:1", "L:-1", "D:3"],
["D:2", "B", "B", "D:0"],
["B", "B", "D:1", "B"],
["B", "D:0", "B", "B"],
["B", "B", "D:0", "B"],
["B", "B", "B", "D:1"]
]

# room detail array structure:
# details = ["description", "description", "description",...]
# room number coresponds to the index number of the array

details = [
"a room made of well-fit and carved stones",
"a room made of carved stone, roughly scraped out into the approximate shape of a cube. The ceiling disappears into the darkness",
"a stone room with boards placed over the floor. The walls have been carved out of the bedrock and the ceiling is low",
"a room made of expertly-constructed red bricks. Floor, ceiling, and walls, all brick",
"a fully wooden-paneled room with a tiled ceiling. The floor is warm to the touch as if headed from underneath",
"an elaborate room with the walls covered in bright-colored silks and a small altar on one side"
]

# object/event details array structure:
# thingies = [["thing 1", "thing 2", "thing 3",...], ["thing 1", "thing 2", "thing 3",...],...]
# index numbers corespond first the specific room for the outer array and then to the specific side of the room for the inner array folling the 12:00, 3:00, 6:00, 9:00 format set up in the room array.

thingies = [
["a wooden door", "a slat door", "a stone door", "a woven mat hanging by nails"],
["a wooden door", "a stone wall", "a stone wall", "a slat door"],
["a stone wall", "a stone wall", "a wooden door", "a stone wall"],
["a brick wall", "a woven mat hanging my nails", "a brick wall", "a brick wall"],
["a wood-paneled wall", "a wood-paneled wall", "a wooden door", "a wood-paneled wall"],
["a stone wall draped with green silk", "a stone wall draped with red silk", "a stone wall draped with yellow silk", "a metal door"]
]

# search parameters
searchables = [
[False, False, False, False],
[False, "There is a false wall here! You slide it over and find a door!", False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False]
]

alterations_rooms = [
[False, False, False, False],
[False, "1|1|D:5", False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False]
]

alterations_thingies = [
[False, False, False, False],
[False, "1|1|a metal door", False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False]
]

alterations_rooms_requirements = [
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False]
]

alterations_thingies_requirements = [
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False],
[False, False, False, False]
]

# the variables for your current direction and location
location = 0
standing = 0

# checks for mess ups and sets if the game is still running
screwups = 0
ohgodyesdontstop = True

# text color codes
GREEN = "\033[92m"
YELLOW = "\033[93m"
NORMAL = "\033[0m"

# clear screen to begin
print("\033[H\033[J", end="")

# handles the input and responds accordingly

while ohgodyesdontstop:
  print(f"You are in {details[location]}. you are facing {thingies[location][standing]}.\nWhat would you like to do?\n     {GREEN}[turn_right, turn_left | go_forward | search | stop_playing]{NORMAL}")
  print(f"----------")

  response = input()
  response = response.strip()

  print(f"----------")

  match response:
    case "turn_right":
      standing += 1
      if(standing > 3):
        standing = 0
    case "turn_left":
      standing -= 1
      if(standing < 0):
        standing = 3
    case "go_forward":
      if(rooms[location][standing] == "B"):
        print("Ooof! You've walked into a wall.")
        print(f"----------")
      else:
        room_element = rooms[location][standing].split(":")
        if(room_element[0] == "L"):
          print("You try the door, but it doesn't budge.")
          print(f"----------")
        elif(room_element[0] == "D"):
          location = int(room_element[1])
    case "search":
      if(searchables[location][standing]):
        print(f"{searchables[location][standing]}")

        if(alterations_rooms[location][standing]):
          if(not alterations_rooms_requirements[location][standing]):
            alt_to_do = alterations_rooms[location][standing].split("|")
            rooms[int(alt_to_do[0])][int(alt_to_do[1])] = alt_to_do[2]

        if(alterations_thingies[location][standing]):
          if(not alterations_thingies_requirements[location][standing]):
            alt_to_do = alterations_thingies[location][standing].split("|")
            thingies[int(alt_to_do[0])][int(alt_to_do[1])] = alt_to_do[2]
        searchables[location][standing] = False
      else:
        print("There is nothing unusual here")
      print(f"----------")
    case "stop_playing":
      print("See ya later!")
      print(f"----------")
      ohgodyesdontstop = False
    case _:
      if(screwups >= 3):
        print("That is not an option.\nIf you need help, please refer to the instructions.")
        screwups = 0
      else:
        print("That is not an option")
        print(f"----------")
        screwups += 1


