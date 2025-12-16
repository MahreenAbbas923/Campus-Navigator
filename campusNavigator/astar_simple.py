from queue import PriorityQueue
from simple_campus import campus_map

# Heuristic function (straight-line distance estimates)
heuristic_values = {
    'Library': 0, 'IT Department': 100, 'Cafeteria': 200, 'Administration Office': 150,
    'Hostel': 300, 'Auditorium': 100, 'Medical Center': 250, 'Sports Complex': 350,
    'Science Lab': 180, 'Parking Lot': 120, 'Botanical Garden': 80
}

def astar_search(start, goal):
    """A* Search algorithm that finds shortest path using heuristic"""
    start = start.title()
    goal = goal.title()
    
    if start not in campus_map or goal not in campus_map:
        print("❌ Error: Location not found in campus!")
        return None, float('inf')
    
    open_set = PriorityQueue()
    open_set.put((heuristic_values[start], 0, [start]))
    g_costs = {start: 0}
    visited = set()
    
    while not open_set.empty():
        f_cost, g_cost, path = open_set.get()
        current = path[-1]
        
        if current in visited:
            continue
            
        visited.add(current)
        
        if current == goal:
            print(f"🎯 A* PATH FOUND!")
            print(f"📍 From: {start} → To: {goal}")
            print(f"📏 Total Distance: {g_cost} meters")
            print(f"🚶 Number of Stops: {len(path) - 1}")
            print(f"🛣️  Path: {' → '.join(path)}")
            return path, g_cost
        
        for neighbor, distance in campus_map[current]:
            if neighbor not in visited:
                new_g_cost = g_cost + distance
                if neighbor not in g_costs or new_g_cost < g_costs[neighbor]:
                    g_costs[neighbor] = new_g_cost
                    f_cost = new_g_cost + heuristic_values[neighbor]
                    new_path = path + [neighbor]
                    open_set.put((f_cost, new_g_cost, new_path))
    
    print(f"❌ No path found from {start} to {goal}!")
    return None, float('inf')