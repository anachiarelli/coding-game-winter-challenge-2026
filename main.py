import sys
import math
from enum import Enum
import random

class Direction(Enum):
    LEFT = 0
    RIGHT = 1
    DOWN = 2
    UP = 3

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.
my_id = int(input())
width = int(input())
height = int(input())

solid_cells = set()
for y in range(height):
    row = input()
    print(row, file=sys.stderr, flush=True)
    for x in range(len(row)):
        cell = row[x]
        if cell == '#':
            solid_cells.add((x, y))
# print(solid_cells, file=sys.stderr, flush=True)

snakebots_per_player = int(input())
my_ids = []
for i in range(snakebots_per_player):
    my_snakebot_id = int(input())
    my_ids.append(my_snakebot_id)
for i in range(snakebots_per_player):
    opp_snakebot_id = int(input())

# game loop
while True:
    powersources_coordinates = []
    power_source_count = int(input())
    for i in range(power_source_count):
        x, y = [int(j) for j in input().split()]
        powersources_coordinates.append((x, y))
    snakebot_count = int(input())

    my_bots = []
    my_bots_heads = []
    blocked_cells = solid_cells.copy()
    
    for i in range(snakebot_count):
        inputs = input().split()
        snakebot_id = int(inputs[0])
        body = inputs[1]
        coordinates = body.split(':')
        for coordinate in coordinates:
            x, y = map(int, coordinate.split(','))
            blocked_cells.add((x, y))
        if snakebot_id in my_ids:
            my_bots.append(snakebot_id)
            x, y = map(int, coordinates[0].split(','))
            my_bots_heads.append((x, y))

    print(my_bots_heads, file=sys.stderr, flush=True)

    # Buying direction tickets: estochastic swarm intelligence based approach
    actions = []
    for i in range(len(my_bots)):
        x, y = my_bots_heads[i]

        # guarantee capturing adjacent powersources
        adjacent_coordinates = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        if ((x + 1, y) in powersources_coordinates):
            actions.append(f"{my_bots[i]} RIGHT")
            continue
        elif ((x - 1, y) in powersources_coordinates):
            actions.append(f"{my_bots[i]} LEFT")
            continue
        elif ((x, y + 1) in powersources_coordinates):
            actions.append(f"{my_bots[i]} DOWN")
            continue
        elif ((x, y - 1) in powersources_coordinates):
            actions.append(f"{my_bots[i]} UP")
            continue

        # if snake is somehow outside the board, come back
        if (x < 0 and (x + 1, y) not in blocked_cells):
            actions.append(f"{my_bots[i]} RIGHT")
            continue
        elif (x > width and (x - 1, y) not in blocked_cells):
            actions.append(f"{my_bots[i]} LEFT")
            continue
        elif (y < 0 and (x, y + 1) not in blocked_cells):
            actions.append(f"{my_bots[i]} DOWN")
            continue
        elif (y > height and (x, y - 1) not in blocked_cells):
            actions.append(f"{my_bots[i]} UP")
            continue

        # The snake must avoid:
        ## falling out of the playing area
        ## crashing into solid cells (scenario, own body, other snakes)
        ## crashing into a direction another friendly snake is heading
        # If the direction is not prohibited, then its a possibility
        pool = []
        if (x - 1 >= 0 and (x - 1, y) not in blocked_cells):
            pool.append(Direction.LEFT.name)
        if (x + 1 < width and (x + 1, y) not in blocked_cells):
            pool.append(Direction.RIGHT.name)
        if (y - 1 >= 0 and (x, y - 1) not in blocked_cells):
            pool.append(Direction.UP.name)
        if (y + 1 < height and (x, y + 1) not in blocked_cells):
            pool.append(Direction.DOWN.name)

        # Foraging: introducing powersource bias
        # Get one more chance of choosing a direction that gets snake closer to a powersource
        for p in range(len(powersources_coordinates)):
            p_x = powersources_coordinates[p][0]
            p_y = powersources_coordinates[p][1]

            if (x - p_x > 0 and (x - 1, y) not in blocked_cells): #left
                pool.append(Direction.LEFT.name)
            if (x - p_x < 0 and (x + 1, y) not in blocked_cells): #right
                pool.append(Direction.RIGHT.name)
            if (y - p_y > 0 and (x, y - 1) not in blocked_cells): #up
                pool.append(Direction.UP.name)
            if (y - p_y < 0 and (x, y + 1) not in blocked_cells): #down
                pool.append(Direction.DOWN.name)       

        # Get a random direction from possibilities
        # print(pool, file=sys.stderr, flush=True) 
        if (pool):
            direction = random.choice(pool)
            
            if direction == Direction.LEFT.name:
                blocked_cells.add((x - 1, y))
            elif direction == Direction.RIGHT.name:
                blocked_cells.add((x + 1, y))
            elif direction == Direction.UP.name:
                blocked_cells.add((x, y - 1))
            elif direction == Direction.DOWN.name:
                blocked_cells.add((x, y + 1))
            actions.append(f"{my_bots[i]} {direction}")

    if (actions):
        print(";".join(actions))
    else:
        print("WAIT") # keep going in the same direction
