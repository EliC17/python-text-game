## Prison Escape, start in cell, go through hallways, cafe, yard, offices
## Find items like, spoon, fork, clothes, shoelace, toothpick for lock picking
## Escapes by having either the (bar of soap and toothpick to pick lock to offices and use keycard to escape) 
## or by using (the mouse and shoelace using the mouse to cause a distraction then grabbing a fork and attacking everyone)
## Cell = 0, Hallway = 1, Cafe = 2, Hallway2 = 5, Yard = 3, Offices = 4

## Location state
state = 0
## Items carried by player
carrying = []

## Win conditions
offices = False
escape1 = False
cafe = False
escape2 = False

########################################################
## Read file and store in dicionary that is stored in a list
with open("task3_data.txt", "r") as file:
    lines = file.readlines()
data = []
for line in lines:
    row = line.strip().split(",")
    data.append(row)
headers = data[0]
data = data[1:]

result = []
for row in data:
    items_in2 = {}
    for i in range(len(headers)):
        items_in2[headers[i]] = [row[i]]
    result.append(items_in2)

print(result)
print(result[0]["item1"])

#######################################################
# Function and class for describing the current location, uses for loop to tell what items the character can see in the room and a description of room
class description:
    def __init__(self, state):
        self.state = state

    def desc(self):
        for i in result[self.state]["room_desc"]:
            print("You are in " + i)
        for i in result[self.state]["action"]:
            print(i)
        for item in result[self.state]["item1"]:
            if item == "":
                pass
            else:
                print("You can see " + item)
        for item in result[self.state]["item2"]:
            if item == "":
                pass
            else:
                print("You can also see " + item)

def describe():
    """instantiates class and print blank line"""
    temp = description(state).desc()
    print("\n")

#######################################################
# Function and class for moving between locations, checks for every direction and state, also check for win conditions
class move_action:
    def __init__(self, direction):
        self.direction = direction

    def move(self):
        if self.direction == "north" and state == 0:
            return 1
        elif self.direction == "south" and state == 1:
            return 0
        elif self.direction == "east" and state == 1:
            return 5
        elif self.direction == "east" and state == 2:
            return 1
        elif self.direction == "west" and state == 5:
            return 1
        elif self.direction == "offices" and state == 5 and offices:
            winCon(self.direction)
            return 4
        elif self.direction == "offices" and state == 5:
            print("You cannot access the offices right now.")
            return 5
        elif self.direction == "yard" and state == 5 and escape1:
            winCon(self.direction)
        elif self.direction == "west" and state == 1 and cafe:
            winCon(self.direction)
            return 2
        elif self.direction == "yard" and state == 5 and escape2:
            winCon(self.direction)
        elif self.direction == "west" and state == 1:
            return 2
        elif self.direction == "yard" and state == 5:
            return 3
        elif self.direction == "inside" and state == 3:
            return 5
        elif self.direction == "hallway" and state == 4:
            return 5
        else:
            print("You cannot go " + str(self.direction) + " from here.")
            return state

def move(direction):
    """Instantiates class and updates state variable"""
    global state
    new_state = move_action(direction).move()
    state = new_state

#########################################################
# Function and class for taking items, adds to carrying and removes from dictionary
class take:
    def __init__(self,obj):
        self.obj = obj

    def mine(self):
        if self.obj in result[state]["item1"]:
            print("You picked up", self.obj)
            carrying.append(self.obj)
            result[state]["item1"].remove(self.obj)
        elif self.obj in result[state]["item2"]:
            print("You picked up", self.obj)
            carrying.append(self.obj)
            result[state]["item2"].remove(self.obj)

def take_cmd(obj):
    """Try to pick up the given object.
    Most objects can only be picked up when in the correct room. Removes from the dictionary where the state matches and adds to carrying
    """
    if len(carrying) < 2:
        if obj == "clothes" and "clothes" in result[state]["item1"]:
            take(obj).mine()
        elif obj == "mouse" and "mouse" in result[state]["item2"]:
            take(obj).mine()
        elif obj == "toothpick" and "toothpick" in result[state]["item1"]:
            take(obj).mine()
        elif obj == "floss" and "floss" in result[state]["item2"]:
            take(obj).mine()
        elif obj == "spoon" and "spoon" in result[state]["item1"]:
            take(obj).mine()
        elif obj == "fork" and "fork" in result[state]["item2"]:
            take(obj).mine()
        elif obj == "shoelace" and "shoelace" in result[state]["item1"]:
            take(obj).mine()
        elif obj == "stick" and "stick" in result[state]["item2"]:
            take(obj).mine()
        elif obj == "keycard" and "keycard" in result[state]["item1"]:
            take(obj).mine()
        elif obj == "paper" and "paper" in result[state]["item2"]:
            take(obj).mine()
        elif obj == "bar of soap" and "bar of soap" in result[state]["item2"]:
            take(obj).mine()
        else:
            print("You cannot pick that up!")
    else:
        print("You cannot pick that up you have too many items!")

#########################################################
# Win condition function, checks if the right conditions are met then ends the game
def winCon(direction):
    if offices and state == 5 and direction == "offices":
        print("You used the soap to lubricate the door lock and the toothpick to pick the door.")
        carrying.clear()
    if escape1 and state == 5 and direction == "yard":
        print("You used the keycard to escape through the prison gate!")
        print("Congrats")
        quit()
    if cafe and state == 1 and direction == "west":
        print("You let the mouse run wild in the cafeteria which distracted all the inmates and prison guards. While distracted you used the shoelace to choke out the guards.")
        print("You need to esacpe get to the yard! Take a weapon with you!")
        carrying.clear()
    if escape2 and state == 5 and direction == "yard":
        print("You used the stolen fork to fight off all the guards making your way through the yard and barging through the gates escaping.")
        print("Congrats")
        quit()

#########################################################
# Drop function to drop item in current room, if the user inputs just 'drop' it will drop the items they are carrying
def drop(obj):
    global carrying, state
    print(obj)
    temp = result[state]["item1"]
    print(len(temp))
    if len(temp) >= 2:
        items = ", ".join(result[state]["item1"])
        print(items)
    else:
        items = temp[0]
        print(items)
    if obj == "":
        try:
            if items == "":
                result[state].update({"item1": [obj]})
                print("You dropped", carrying[0],"in", state)
                carrying.clear()
            else:
                print(items)
                result[state].update({"item1": [obj,items]})
                print(result[state]["item1"])
                print("You dropped", carrying[0],"in", state)
                carrying.clear()
        except:
            pass
    else:
        try:
            result[state].update({"item1": [obj,items]})
            print(result[state]["item1"])
            carrying.remove(obj)
            print("You dropped", obj,"in", state)
        except:
            print("There is nothing in your inventory to drop.")

#########################################################
# Inventory Fucntion
def inventory():
    if not carrying:
        print("You have no items")
    else:
        print("You have: ")
        for item in carrying:
            print(item)

#########################################################
# The main loop that processes the player's input commands, and checks for win condition updates, 25 turns
def main():
    global offices, escape1, cafe, escape2
    print("")
    print("Try commands go 'direction', take or drop 'object', inventory or quit.")
    for turn in range(25, 0, -1):
        if "bar of soap" in carrying and "toothpick" in carrying:
            offices = True
        if "keycard" in carrying:
            escape1 = True
        if "mouse" in carrying and "shoelace" in carrying:
            cafe = True
            print(cafe)
        if "fork" in carrying and cafe:
            escape2 = True
        describe()
        cmd = input("Enter your command " + str(turn) + "> ")
        cmd = cmd.strip().lower() # remove white spaces and make lower case
        if cmd == "quit":
            break
        elif "go" in cmd:
            where = cmd[3:]
            move(where.strip())
        elif "take" in cmd:
            obj_name = cmd[5:]
            take_cmd(obj_name.strip())
        elif "drop" in cmd:
            obj_name = cmd[5:]
            drop(obj_name.strip())
        elif "inventory" in cmd:
            inventory()
        else:
            print("I do not understand '" + cmd + "'.  Try go/take/drop/inventory/quit")
    print("Game over")
    quit()

if __name__ == "__main__":
    main()