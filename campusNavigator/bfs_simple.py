from collections import deque
from simple_campus import campus_map

def bfs_search(start, goal):
    """Simple BFS that finds path with fewest stops"""
    start = start.title()
    goal = goal.title()
    
    if start not in campus_map or goal not in campus_map:
        print("❌ Error: Location not found in campus!")
        return None
    
    visited = set()
    queue = deque()
    queue.append([start])  # Store paths in queue
    
    while queue:
        path = queue.popleft()
        current = path[-1]
        
        if current == goal:
            # Calculate total distance
            total_distance = 0
            for i in range(len(path) - 1):
                for neighbor, dist in campus_map[path[i]]:
                    if neighbor == path[i + 1]:
                        total_distance += dist
                        break
            
            print(f"🎯 BFS PATH FOUND!")
            print(f"📍 From: {start} → To: {goal}")
            print(f"📏 Total Distance: {total_distance} meters")
            print(f"🚶 Number of Stops: {len(path) - 1}")
            print(f"🛣️  Path: {' → '.join(path)}")
            return path
        
        if current in visited:
            continue
            
        visited.add(current)
        
        # Explore all neighbors
        for neighbor, distance in campus_map[current]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                queue.append(new_path)
    
    print(f"❌ No path found from {start} to {goal}!")
    return None
