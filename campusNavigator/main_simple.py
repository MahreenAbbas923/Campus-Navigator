import os
from bfs_simple import bfs_search
from dfs_simple import dfs_search
from ucs_simple import ucs_search
from astar_simple import astar_search 
from compare_algorithms import compare_all_algorithms
from simple_campus import campus_map

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_all_connections():
    """Show all connections between locations"""
    print("\nALL CAMPUS CONNECTIONS:")
    print("-" * 40)
    for location, connections in campus_map.items():
        connection_str = ", ".join([f"{neighbor}({dist}m)" for neighbor, dist in connections])
        print(f"{location}: {connection_str}")

def find_all_routes_to_destination(goal):
    """Find routes from all locations to a specific destination"""
    print(f"\nROUTES TO {goal}:")
    print("-" * 40)
    for start in campus_map.keys():
        if start != goal:
            print(f"\nFrom {start}:")
            # Use BFS to find shortest path by stops
            visited = set()
            queue = []
            queue.append([start])
            
            while queue:
                path = queue.pop(0)
                current = path[-1]
                
                if current == goal:
                    # Calculate distance
                    total_dist = 0
                    for i in range(len(path) - 1):
                        for neighbor, dist in campus_map[path[i]]:
                            if neighbor == path[i + 1]:
                                total_dist += dist
                                break
                    print(f"  Path: {' → '.join(path)} ({total_dist}m)")
                    break
                
                if current in visited:
                    continue
                    
                visited.add(current)
                
                for neighbor, distance in campus_map[current]:
                    if neighbor not in visited:
                        new_path = path + [neighbor]
                        queue.append(new_path)

def show_algorithm_info():
    """Display information about each algorithm"""
    """Display information about each algorithm"""
    print("\nALGORITHM INFORMATION:")
    print("-" * 50)
    print("BFS (Breadth-First Search):")
    print("  - Finds path with FEWEST STOPS")
    print("  - Best for: Minimum location changes")
    print("  - Guarantees: Shortest by stops")
    print()
    print("DFS (Depth-First Search):")
    print("  - Finds ANY available path")
    print("  - Best for: When any route will work")
    print("  - Note: May find longer paths")
    print()
    print("UCS (Uniform Cost Search):")
    print("  - Finds SHORTEST DISTANCE path")
    print("  - Best for: Minimum walking distance")
    print("  - Guarantees: Optimal shortest path")
    print()
    print("A* (A-Star Search):")
    print("  - Finds SHORTEST PATH using heuristics")
    print("  - Best for: Fastest optimal path finding")
    print("  - Guarantees: Optimal + Faster than UCS")
    print("  - Uses: Actual cost + Estimated cost to goal")
    print("  - Smart: Focuses search towards destination")

def find_direct_connections(location):
    """Show all direct connections from a location"""
    if location in campus_map:
        print(f"\nDIRECT CONNECTIONS FROM {location}:")
        print("-" * 40)
        for neighbor, distance in campus_map[location]:
            print(f"  → {neighbor} ({distance}m)")
    else:
        print("Location not found!")

def main():
    """Main program - Enhanced menu with more options"""
    while True:
        clear_screen()
        print("=" * 50)
        print("          CAMPUS NAVIGATOR")
        print("=" * 50)
        
        # Show available locations
        print("\nAvailable Locations:")
        print("-" * 30)
        locations = list(campus_map.keys())
        for i, location in enumerate(locations, 1):
            print(f"{i:2d}. {location}")
        
        # Enhanced menu with more options
        print("\n" + "-" * 40)
        print("MAIN MENU:")
        print("1. Find Route with BFS (Fewest Stops)")
        print("2. Find Route with DFS (Any Path)") 
        print("3. Find Route with UCS (Shortest Distance)")
        print("4. Find Route with A* (Smart Shortest Path)")  # ← ADD THIS LINE
        print("5. Compare All Algorithms")
        print("6. View All Campus Connections")
        print("7. Find Routes to Specific Destination") 
        print("8. Show Direct Connections from Location")
        print("9. Algorithm Information")
        print("10. Exit")  # ← CHANGE 9 to 10
        print("-" * 40)
        
        choice = input("\nEnter your choice (1-10): ").strip()
        
        if choice in ['1', '2', '3', '4']:
            clear_screen()
            print("FIND ROUTE")
            print("=" * 40)
            
            # Get input
            start = input("Enter START location: ").strip().title()
            goal = input("Enter DESTINATION: ").strip().title()
            
            # Validate
            if start not in campus_map or goal not in campus_map:
                print("\nError: Location not found!")
                input("Press Enter to continue...")
                continue
            
            if start == goal:
                print("\nError: Start and destination are same!")
                input("Press Enter to continue...")
                continue
            
            # Run algorithm
            print(f"\nSearching from {start} to {goal}...")
            print("-" * 40)
            
            if choice == '1':
                bfs_search(start, goal)
            elif choice == '2':
                dfs_search(start, goal)
            elif choice == '3':
                ucs_search(start, goal)
            elif choice == '4':  # ← ADD THIS BLOCK
                astar_search(start, goal)
            elif choice == '5':
                compare_all_algorithms(start, goal)
            
            input("\nPress Enter to continue...")
            
        elif choice == '6':
            clear_screen()
            print("ALL CAMPUS CONNECTIONS")
            print("=" * 40)
            display_all_connections()
            input("\nPress Enter to continue...")
            
        elif choice == '7':
            clear_screen()
            print("FIND ROUTES TO DESTINATION")
            print("=" * 40)
            goal = input("Enter DESTINATION location: ").strip().title()
            if goal in campus_map:
                find_all_routes_to_destination(goal)
            else:
                print("Location not found!")
            input("\nPress Enter to continue...")
            
        elif choice == '8':
            clear_screen()
            print("DIRECT CONNECTIONS")
            print("=" * 40)
            location = input("Enter location: ").strip()
            find_direct_connections(location)
            input("\nPress Enter to continue...")
            
        elif choice == '9':
            clear_screen()
            print("ALGORITHM INFORMATION")
            print("=" * 40)
            show_algorithm_info()
            input("\nPress Enter to continue...")
            
        elif choice == '10':
            print("\nThank you for using Campus Navigator!")
            break
            
        else:
            print("\nInvalid choice! Please enter 1-10.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()