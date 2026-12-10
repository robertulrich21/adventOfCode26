

f = open("./input","rt") 
instructions = f.read()
instructions = instructions.strip()

waypoints=["r", "o", "y", "g", "b", "v"]

print(waypoints)
print("--------------------------------------")

def getSteps(waypoints, instructions):

    robot_index=0
    for i in instructions:

        print(f"new instruction: {i}, currentPos: {str(robot_index%len(waypoints))} ")
        robot_index = robot_index + 1
        while waypoints[robot_index % len(waypoints)] != i:
            robot_index = robot_index + 1
        print(f"currentPos after travel: {str(robot_index%len(waypoints))}")
        print(f"steps done: {robot_index}")

def sortInstructionsForMax(waypoints, instructions):
    instructions=str(instructions)
    robot_index=0
    while len(instructions) > 0:
        for i in range(6,0, -1):
            if waypoints[(i+robot_index)%len(waypoints)] in instructions:
                instructions=instructions.replace(waypoints[(i+robot_index)%len(waypoints)],"",1)
                robot_index = robot_index + i
                break 
    
    print("Max Way in Worst Case of Instructions: " + str(robot_index))        

getSteps(waypoints, instructions)
sortInstructionsForMax(waypoints, instructions)
