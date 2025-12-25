rows = 0
cols = 0
grid = []
vis = []

dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]

road = ""
ansRoad = ["z"] * 1000


def cantGo(i, j):
    return (
            i < 0 or j < 0 or
            i >= rows or j >= cols or
            grid[i][j] == '#' or
            vis[i][j] == 1
    )


def isArrived(i, j):
    return i == rows - 1 and j == cols - 1


def mazeSolver(i, j):
    global road, ansRoad

    if cantGo(i, j):
        return int(1e9)

    if isArrived(i, j):
        if len(road) < len(ansRoad):
            ansRoad = list(road)
        return 1

    ans = int(1e9)
    vis[i][j] = 1

    for dir in range(4):  # 0 1 2 3
        if dir == 0:
            road += 'U'
        elif dir == 1:
            road += 'D'
        elif dir == 2:
            road += 'R'
        else:
            road += 'L'
                            
        ans = min(ans, mazeSolver(i + dx[dir], j + dy[dir]) + 1)
        road = road[:-1]

    vis[i][j] = 0
    return ans


# ================= MAIN =================

rows = int(input("Enter the number of rows : "))
cols = int(input("Enter the number of cols : "))

print("Enter the grid : ")
grid = []
for _ in range(rows):
    row = input().strip()
    grid.append(list(row))

vis = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    vis.append(row)

ans = mazeSolver(0, 0)

if ans == int(1e9):
    print("I CAN'T GO")
else:
    print("Shortest path length:", ans)
    print("Path:", "".join(ansRoad))
