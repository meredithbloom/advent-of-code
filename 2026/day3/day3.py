one_sq ="""#...#
.....
.....
.....
#...#"""

two_sq = """#..#
.##.
.##.
#..#"""

five_sq = """#.#.#
.....
#.#.#
.....
#.#.#"""

thirty_sq= """#####
#####
#####
#####
#####"""

# (delta_row, delta_column)
dirs_4 = [(-1,0), (1,0), (0,-1), (0,1)] # up, down, left, right
dirs_8 = dirs_4 + [(-1,-1), (-1,1), (1,-1), (1,1)] # plus diagonals

tree_map = list()

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        tree_row = line.strip()
        tree_map.append(list(tree_row))


# print(tree_map)

w = len(tree_map[0])
h = len(tree_map)

# print(w, h)

squares_count = 0

# iterate through every point on the map
# each time we see a (#), we need to search for the vertical (below) and horizontal (to the right) neighbors
# if we find two neighbors that are equidistant, we need to check the diagonal from the original tree
# if that node is a tree we have a square
for i in range(h):
    for j in range(w):
        if tree_map[i][j] != "#":
            # print(f"no tree found at coordinate {i,j}")
            continue
        current_node = tree_map[i][j]
        # print(f"current node is at coordinate {i, j}")
        # search for neighboring trees
        d = 1
        while d <= min(w - j - 1, h - i - 1):
            if tree_map[i + d][j] == "#" and tree_map[i][j + d] == "#":
                if tree_map[i+d][j+d] == "#":
                    # we have a square
                    squares_count += 1
            d += 1

print(f"Total number of squares is {squares_count}")
