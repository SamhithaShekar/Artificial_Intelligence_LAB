
def astar(graph, h, start, goal):

    open_list = [(h[start], 0, start, [start])]

    while open_list:
        open_list.sort()

        f, g, node, path = open_list.pop(0)

        if node == goal:
            print("Path:", path)
            print("Cost:", g)
            return

        for child, cost in graph[node]:
            if child not in path:
                ng = g + cost
                open_list.append((ng + h[child], ng, child, path + [child]))

    print("No path found!")


graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

h = {
    'A': 4, 'B': 3, 'C': 4, 'D': 2,
    'E': 1, 'F': 2, 'G': 0
}

astar(graph, h, 'A', 'G')
