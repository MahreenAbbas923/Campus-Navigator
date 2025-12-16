# 🗺️ Campus Navigator

A Python-based pathfinding application that demonstrates and compares different graph traversal algorithms for navigating a university campus. This project implements and visualizes four fundamental search algorithms to find optimal routes between campus locations.

## ✨ Features

- **Multiple Search Algorithms**: Compare performance of BFS, DFS, UCS, and A* algorithms
- **Interactive Menu System**: User-friendly terminal interface with multiple options
- **Real-time Path Comparison**: See how different algorithms approach the same problem
- **Comprehensive Campus Map**: 16 interconnected locations with realistic distances
- **Detailed Algorithm Information**: Learn about each algorithm's strengths and use cases
- **Route Analysis**: View all connections, direct paths, and multiple route options

## 🔍 Implemented Algorithms

### 1. **BFS (Breadth-First Search)**
- **Goal**: Finds path with the fewest stops
- **Use Case**: Best when minimizing location changes
- **Guarantee**: Shortest path by number of stops

### 2. **DFS (Depth-First Search)**
- **Goal**: Finds any available path
- **Use Case**: When any route will work
- **Note**: May find longer paths but uses less memory

### 3. **UCS (Uniform Cost Search)**
- **Goal**: Finds shortest distance path
- **Use Case**: Minimizing total walking distance
- **Guarantee**: Optimal shortest path by distance

### 4. **A\* (A-Star Search)**
- **Goal**: Finds shortest path using heuristics
- **Use Case**: Fastest optimal pathfinding
- **Guarantee**: Optimal solution, faster than UCS
- **Strategy**: Uses actual cost + estimated cost to goal

## 📍 Campus Locations

The application includes 16 campus locations:

- Library
- IT Department
- Cafeteria
- Administration Office
- Hostel
- Auditorium
- Medical Center
- Sports Complex
- Science Lab
- Parking Lot
- Botanical Garden
- Engineering Block
- Finance Office
- Gymnasium
- Research Center
- Student Center

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- No external dependencies required (uses only standard library)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/campus-navigator.git
cd campus-navigator
```

2. Run the application:
```bash
python main_simple.py
```

## 💻 Usage

### Main Menu Options

1. **Find Route with BFS** - Find path with fewest stops
2. **Find Route with DFS** - Find any available path
3. **Find Route with UCS** - Find shortest distance path
4. **Find Route with A*** - Find optimal path using heuristics
5. **Compare All Algorithms** - See all algorithms side-by-side
6. **View All Campus Connections** - Display complete map
7. **Find Routes to Specific Destination** - Show all paths to a location
8. **Show Direct Connections** - View immediate neighbors
9. **Algorithm Information** - Learn about each algorithm
10. **Exit** - Close the application

### Example Usage

```python
# Compare all algorithms for a specific route
Enter your choice (1-10): 5
Enter START location: Library
Enter DESTINATION: Medical Center

# Output shows:
# - BFS path with fewest stops
# - DFS exploratory path
# - UCS optimal distance path
# - A* smart optimal path
# - Side-by-side comparison of results
```

## 📁 Project Structure

```
campusNavigator/
│
├── main_simple.py          # Main application with menu system
├── simple_campus.py        # Campus map graph definition
├── bfs_simple.py          # Breadth-First Search implementation
├── dfs_simple.py          # Depth-First Search implementation
├── ucs_simple.py          # Uniform Cost Search implementation
├── astar_simple.py        # A* Search implementation
└── compare_algorithms.py  # Algorithm comparison utility
```

## 🎓 Educational Value

This project is ideal for:

- **Computer Science Students**: Understanding graph traversal algorithms
- **Algorithm Enthusiasts**: Comparing pathfinding strategies
- **Interview Preparation**: Classic algorithms implementation
- **Teaching**: Demonstrating AI search techniques

## 🔧 Technical Details

- **Data Structure**: Dictionary-based adjacency list representation
- **Path Storage**: List-based path tracking
- **Cost Calculation**: Dynamic distance computation
- **Heuristic Function**: Pre-computed straight-line distance estimates for A*
- **Queue Management**: `collections.deque` for BFS, `PriorityQueue` for UCS/A*

## 📊 Algorithm Comparison Example

```
Library → Medical Center

BFS: 2 stops, 350m (Library → Auditorium → Medical Center)
DFS: Variable stops (explores depth-first)
UCS: 350m optimal (Library → Auditorium → Medical Center)
A*:  350m optimal (fewer nodes explored than UCS)
```

## 🤝 Contributing

Contributions are welcome! Ideas for enhancement:

- Add more campus locations
- Implement bidirectional search
- Add visualization with graphs
- Include time complexity analysis
- Create GUI interface
- Add obstacle avoidance

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

Created as an educational project to demonstrate pathfinding algorithms in a practical campus navigation context.

## 🌟 Acknowledgments

- Inspired by classic AI pathfinding problems
- Graph structure similar to the Romania map problem from AI textbooks
- Algorithms based on fundamental computer science concepts

---

**⭐ If you find this project helpful, please consider giving it a star!**
