from queue import PriorityQueue
from simple_campus import campus_map

def ucs_search(start, goal):
    """Simple UCS that finds shortest distance path"""
    start = start.title()
    goal = goal.title()
    
    if start not in campus_map or goal not in campus_map:
        print("❌ Error: Location not found in campus!")
        return None, float('inf')
    
    visited = set()
    pq = PriorityQueue()
    pq.put((0, [start]))  # (cost, path)
    
    while not pq.empty():
        cost, path = pq.get()
        current = path[-1]
        
        if current in visited:
            continue
            
        visited.add(current)
        
        if current == goal:
            print(f"🎯 UCS PATH FOUND!")
            print(f"📍 From: {start} → To: {goal}")
            print(f"📏 Total Distance: {cost} meters")
            print(f"🚶 Number of Stops: {len(path) - 1}")
            print(f"🛣️  Path: {' → '.join(path)}")
            return path, cost
        
        # Explore neighbors
        for neighbor, distance in campus_map[current]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                new_cost = cost + distance
                pq.put((new_cost, new_path))
    
    print(f"❌ No path found from {start} to {goal}!")
    return None, float('inf')

