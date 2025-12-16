from bfs_simple import bfs_search
from dfs_simple import dfs_search
from ucs_simple import ucs_search
from astar_simple import astar_search 
from simple_campus import campus_map


def compare_all_algorithms(start, goal):
    start = start.title()
    goal = goal.title()
    
    print(f"\n🔍 COMPARING ALGORITHMS: {start} → {goal}")
    print("=" * 70)
    
    print("\n1. 🧭 BFS (Fewest Stops):")
    bfs_path = bfs_search(start, goal)
    
    print("\n2. 🔍 DFS (Any Path):")
    dfs_path = dfs_search(start, goal)
    
    print("\n3. 📏 UCS (Shortest Distance):")
    ucs_path, ucs_cost = ucs_search(start, goal)
    
    print("\n4. ⭐ A* (Smart Shortest Path):")  # ← ADD THIS BLOCK
    astar_path, astar_cost = astar_search(start, goal)
    
    print("\n" + "=" * 70)
    print("🏆 SUMMARY: Each algorithm has different strategies!")
    print("=" * 70)