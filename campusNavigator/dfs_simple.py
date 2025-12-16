from simple_campus import campus_map

def dfs_search(start, goal):
    """Iterative DFS using a stack to find any path."""
    start = start.title()
    goal = goal.title()
    
    if start not in campus_map or goal not in campus_map:
        print("❌ Error: Location not found in campus!")
        return None

    visited = set()
    stack = [[start]]  # stack stores entire paths, like BFS queue does

    while stack:
        # Pop the top path (LIFO behavior)
        path = stack.pop()
        current = path[-1]

        # Goal check
        if current == goal:
            total_distance = 0
            for i in range(len(path) - 1):
                for neighbor, dist in campus_map[path[i]]:
                    if neighbor == path[i + 1]:
                        total_distance += dist
                        break

            print("🎯 DFS PATH FOUND!")
            print(f"📍 From: {start} → To: {goal}")
            print(f"📏 Total Distance: {total_distance} meters")
            print(f"🚶 Number of Stops: {len(path) - 1}")
            print(f"🛣️ Path: {' → '.join(path)}")
            return path

        # Mark node visited
        visited.add(current)

        # Explore neighbors (push onto stack)
        for neighbor, distance in campus_map[current]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                stack.append(new_path)

    print("⚠️ No path found.")
    return None


