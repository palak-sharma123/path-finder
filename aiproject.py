import pygame
import heapq
import math

pygame.init()

WIDTH, HEIGHT = 900, 650
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Pathfinding Game")

# Colors
BG = (10, 15, 30)
NODE = (120, 170, 255)
PATH = (0, 255, 200)
START = (0, 255, 100)
GOAL = (255, 80, 80)
WHITE = (255,255,255)
PLAYER = (255,255,0)

font = pygame.font.SysFont("Arial", 20)

# Graph
nodes = {
    "A": (100, 100),
    "B": (300, 100),
    "C": (500, 100),
    "D": (200, 300),
    "E": (400, 300),
    "F": (700, 400)
}

edges = {
    "A": [("B",2)],
    "B": [("A",2),("C",3),("D",4)],
    "C": [("B",3),("E",5)],
    "D": [("B",4),("E",2)],
    "E": [("C",5),("D",2),("F",3)],
    "F": [("E",3)]
}

start = None
goal = None
path = []
step = 0
algo_name = ""
cost = 0

# -------- BFS --------
def bfs(s, g):
    queue = [(s, [s], 0)]
    visited = set()
    while queue:
        node, p, c = queue.pop(0)
        if node == g:
            return p, c
        if node in visited:
            continue
        visited.add(node)
        for n,w in edges[node]:
            queue.append((n, p+[n], c+w))

# -------- DFS --------
def dfs(s, g):
    stack = [(s, [s], 0)]
    visited = set()
    while stack:
        node, p, c = stack.pop()
        if node == g:
            return p, c
        if node in visited:
            continue
        visited.add(node)
        for n,w in edges[node]:
            stack.append((n, p+[n], c+w))

# -------- A* --------
def heuristic(a, b):
    x1, y1 = nodes[a]
    x2, y2 = nodes[b]
    return math.hypot(x1 - x2, y1 - y2)

def astar(s, g):
    heap = [(0, s, [s], 0)]
    visited = set()
    while heap:
        f, node, p, c = heapq.heappop(heap)
        if node == g:
            return p, c
        if node in visited:
            continue
        visited.add(node)
        for n,w in edges[node]:
            new_cost = c + w
            heapq.heappush(heap,
                (new_cost + heuristic(n,g), n, p+[n], new_cost))

# -------- Draw --------
def draw():
    win.fill(BG)

    # edges
    for n in edges:
        for nei,_ in edges[n]:
            pygame.draw.line(win, (50,100,200), nodes[n], nodes[nei], 2)

    # path
    for i in range(len(path)-1):
        pygame.draw.line(win, PATH, nodes[path[i]], nodes[path[i+1]], 5)

    # nodes
    for n,pos in nodes.items():
        color = NODE
        if n == start:
            color = START
        elif n == goal:
            color = GOAL

        pygame.draw.circle(win, color, pos, 18)
        txt = font.render(n, True, WHITE)
        win.blit(txt, (pos[0]-5, pos[1]-10))

    # moving dot
    if path:
        pygame.draw.circle(win, PLAYER, nodes[path[step]], 10)

    # UI Panel
    win.blit(font.render("Click: Start → Goal", True, WHITE), (10,10))
    win.blit(font.render("1=BFS  2=DFS  3=A*", True, WHITE), (10,35))
    win.blit(font.render("Press R to Reset", True, WHITE), (10,60))

    if algo_name:
        win.blit(font.render(f"Algorithm: {algo_name}", True, WHITE), (650,20))
        win.blit(font.render(f"Cost: {cost}", True, WHITE), (650,50))

    pygame.display.update()

# -------- Click detect --------
def get_node(pos):
    for n,p in nodes.items():
        if math.hypot(pos[0]-p[0], pos[1]-p[1]) < 20:
            return n
    return None

# -------- MAIN LOOP --------
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(12)

    if path:
        if step < len(path) - 1:
            step += 1

    draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            node = get_node(pygame.mouse.get_pos())

            if node:
                if start is None:
                    start = node
                elif goal is None:
                    goal = node
                else:
                    start = node
                    goal = None
                    path = []
                    step = 0
                    algo_name = ""

        # Key press
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                start = None
                goal = None
                path = []
                step = 0
                algo_name = ""

            if start and goal:
                step = 0
                if event.key == pygame.K_1:
                    path, cost = bfs(start, goal)
                    algo_name = "BFS"
                elif event.key == pygame.K_2:
                    path, cost = dfs(start, goal)
                    algo_name = "DFS"
                elif event.key == pygame.K_3:
                    path, cost = astar(start, goal)
                    algo_name = "A*"

pygame.quit()