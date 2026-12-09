
def dfs(start, goal):
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()
        key = tuple(state)

        if state == goal:
            print("Solution Found!")

            for step in path + [state]:
                for i in range(0, 9, 3):
                    print(step[i:i+3])
                print()

            return

        if key not in visited:
            visited.add(key)
            pos = state.index(0)

            for m in [-3, 3, -1, 1]:
                new = pos + m

                if 0 <= new < 9 and not (
                    (m == -1 and pos % 3 == 0) or
                    (m == 1 and pos % 3 == 2)
                ):
                    s = state.copy()
                    s[pos], s[new] = s[new], s[pos]

                    if tuple(s) not in visited:
                        stack.append((s, path + [state]))

    print("No solution found!")


start = [1, 2, 3, 4, 0, 6, 7, 5, 8]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

dfs(start, goal)
