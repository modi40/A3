graph = {
    1: [2, 3, 4],
    2: [1, 4, 5],
    3: [1, 4],
    4: [1, 2, 3, 7],
    5: [2, 6, 7],
    6: [5, 7],
    7: [4, 5, 6]
}

visited = set()

def dfs(node, goal):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        if node == goal:
            return True
        for neighbour in graph[node]:
            if dfs(neighbour, goal):
                return True
    return False

start = int(input("Enter initial node: "))
goal = int(input("Enter goal node: "))
print("DFS Traversal:")
if not dfs(start, goal):
    print("\nGoal node not found")
