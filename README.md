# Graph Navigator - Graph Algorithms Console Application

**Author:** [Вариев Дамир]

## Description

Graph Navigator is a console-based application for creating, manipulating, and analyzing graphs. It supports multiple graph types (directed, undirected, weighted) and implements classic graph algorithms including BFS, DFS, and Dijkstra's shortest path. All graphs can be saved to and loaded from JSON files.

## Features

- **Multiple graph types** - Directed, Undirected, and Weighted graphs
- **Graph operations** - Add/remove nodes and edges
- **Graph traversals** - BFS (Breadth-First Search) and DFS (Depth-First Search)
- **Shortest path** - Dijkstra's algorithm for weighted graphs, BFS for unweighted
- **Factory pattern** - Create different graph types using Factory pattern
- **JSON storage** - Save and load graphs to/from JSON files
- **Input validation** - Comprehensive validation for all user inputs

## Architecture

### Design Patterns Used

| Pattern | Implementation |
|---------|----------------|
| **Factory Pattern** | GraphFactory creates different graph types (Directed, Undirected, Weighted) |
| **MVC Pattern** | Separation of Model (data), View (UI), and Controller (logic) |
| **Strategy Pattern** | Different traversal and pathfinding algorithms |

### OOP Principles

| Principle | Implementation |
|-----------|----------------|
| **Encapsulation** | Private attributes with getters/setters in GraphNode class |
| **Inheritance** | DirectedGraph, UndirectedGraph, WeightedGraph inherit from Graph |
| **Polymorphism** | Different add_edge() implementations for graph types |
| **Abstraction** | Base Graph class with abstract methods |

## Architecture Diagram
┌─────────────────────────────────────────────────────────────┐
│ MAIN.py │
└─────────────────────────────────────────────────────────────┘
│
┌───────────────────┼───────────────────┐
▼ ▼ ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ MODELS │ │ VIEW │ │ CONTROLLER │
├───────────────┤ ├───────────────┤ ├───────────────┤
│ - GraphNode │ │ - Menu display│ │ - Command │
│ - Graph │ │ - User input │ │ processing │
│ - Directed │ │ - Output │ │ - Algorithm │
│ - Undirected │ │ - Helpers │ │ execution │
│ - Weighted │ └───────────────┘ └───────────────┘
└───────────────┘
│
▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ FACTORY │ │ ALGORITHMS │ │ STORAGE │
├───────────────┤ ├───────────────┤ ├───────────────┤
│ - GraphFactory│ │ - BFS │ │ - JSON save │
│ - Register │ │ - DFS │ │ - JSON load │
│ types │ │ - Dijkstra │ └───────────────┘
└───────────────┘ │ - Shortest │
│ path │
└───────────────┘

text

## Installation & Run

### Prerequisites
- Python 3.8 or higher
- Git

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/IslamNIZ222/graphnavigator.git
cd graphnavigator
Run the application

bash
python main.py
Run tests

bash
python tests/test_graph_navigator.py
Project Structure
text
graphnavigator/
├── main.py                 # Entry point
├── models/
│   ├── __init__.py
│   ├── graph_node.py      # Node/vertex representation
│   └── graph.py           # Graph classes (Directed, Undirected, Weighted)
├── factories/
│   ├── __init__.py
│   └── graph_factory.py   # Factory pattern implementation
├── algorithms/
│   ├── __init__.py
│   ├── traversals.py      # BFS and DFS algorithms
│   └── shortest_path.py   # Dijkstra and BFS shortest path
├── storage/
│   ├── __init__.py
│   └── json_storage.py    # JSON save/load operations
├── utils/
│   ├── __init__.py
│   └── validators.py      # Input validation utilities
├── tests/
│   ├── __init__.py
│   └── test_graph_navigator.py # Test suite
├── data/
│   └── graph.json         # Persistent storage (created automatically)
├── .gitignore
└── README.md
Usage Examples
Example 1: Creating a Directed Graph
text
============================================================
GRAPH NAVIGATOR - Explore Graphs with BFS, DFS & Dijkstra
============================================================
Create new graph (1) or load existing (2)? 1

Available graph types: ['directed', 'undirected', 'weighted']
Enter graph type: directed
Created new directed graph successfully!

MENU:
1. Add node
2. Remove node
3. Add edge
4. Remove edge
5. Display graph
6. BFS Traversal
7. DFS Traversal
8. Find shortest path
9. Save graph to JSON
10. Load graph from JSON
11. Exit
Example 2: Building a Graph
text
Choose option (1-11): 1
Enter node ID: A
Node 'A' added successfully!

Choose option (1-11): 1
Enter node ID: B
Node 'B' added successfully!

Choose option (1-11): 1
Enter node ID: C
Node 'C' added successfully!

Choose option (1-11): 1
Enter node ID: D
Node 'D' added successfully!

Choose option (1-11): 3
Enter source node ID: A
Enter target node ID: B
Edge added: A -> B (weight: 1.0)

Choose option (1-11): 3
Enter source node ID: B
Enter target node ID: C
Edge added: B -> C (weight: 1.0)

Choose option (1-11): 3
Enter source node ID: A
Enter target node ID: C
Edge added: A -> C (weight: 1.0)
Example 3: Displaying Graph
text
Choose option (1-11): 5

Graph Type: DirectedGraph
Nodes (4): A, B, C, D

Edges:
  A -> B
  A -> C
  B -> C
Example 4: BFS Traversal
text
Choose option (1-11): 6

Available nodes: A, B, C, D
Enter starting node: A

BFS Traversal from 'A': A -> B -> C -> D
Example 5: DFS Traversal
text
Choose option (1-11): 7

Available nodes: A, B, C, D
Enter starting node: A

DFS Traversal from 'A': A -> C -> B -> D
Example 6: Shortest Path (Weighted Graph)
text
Create weighted graph:
Enter graph type: weighted

Add nodes: A, B, C, D

Add weighted edges:
A -> B (weight: 2)
B -> C (weight: 3)
A -> C (weight: 5)
C -> D (weight: 1)

Choose option (1-11): 8
Enter start node: A
Enter end node: D

Shortest path: A -> B -> C -> D
Distance: 6.0
Example 7: Saving and Loading Graph
text
Choose option (1-11): 9
SUCCESS: Graph saved to C:\Users\...\graphnavigator\data\graph.json

Choose option (1-11): 10
Loaded graph data with 4 nodes
Graph loaded successfully!

Graph Type: DirectedGraph
Nodes (4): A, B, C, D
Edges:
  A -> B
  A -> C
  B -> C
Example 8: Weighted Graph with Dijkstra
text
Create weighted graph: weighted

Add nodes: A, B, C, D, E

Add weighted edges:
A -> B (weight: 4)
A -> C (weight: 2)
B -> C (weight: 1)
B -> D (weight: 5)
C -> D (weight: 8)
C -> E (weight: 10)
D -> E (weight: 2)

Display graph:
Graph Type: WeightedGraph
Nodes (5): A, B, C, D, E

Edges:
  A -> B [weight: 4.0]
  A -> C [weight: 2.0]
  B -> C [weight: 1.0]
  B -> D [weight: 5.0]
  C -> D [weight: 8.0]
  C -> E [weight: 10.0]
  D -> E [weight: 2.0]

Find shortest path from A to E:
Shortest path: A -> C -> B -> D -> E
Distance: 13.0
Testing
Positive Test Cases
Creating directed, undirected, and weighted graphs

Adding and removing nodes

Adding and removing edges

BFS traversal on connected graph

DFS traversal on connected graph

Shortest path in weighted graph (Dijkstra)

Shortest path in unweighted graph (BFS)

Saving and loading graphs

Negative Test Cases
Adding duplicate nodes

Removing non-existent nodes

Adding edges between non-existent nodes

BFS/DFS on empty graph

Shortest path with non-existent nodes

Invalid graph type selection

Negative weights in weighted graph

Edge Cases
Empty graph operations

Single node graph

Disconnected graph traversal

Graph with cycles

Maximum node ID length (50 chars)

Maximum weight value (1,000,000)

Self-loops

Test Results
bash
$ python tests/test_graph_navigator.py

============================================================
RUNNING GRAPH NAVIGATOR TESTS
============================================================

Test 1: Graph Creation
OK: Graph creation tests passed!

Test 2: Node Operations
OK: Node operations tests passed!

Test 3: Edge Operations
OK: Edge operations tests passed!

Test 4: Graph Traversals (BFS/DFS)
OK: Traversal tests passed!

Test 5: Shortest Path Algorithms
OK: Shortest path tests passed!

Test 6: Input Validators
OK: Validator tests passed!

Test 7: Edge Cases
OK: Edge cases tests passed!

============================================================
ALL TESTS PASSED SUCCESSFULLY!
============================================================
Algorithm Complexity
Algorithm	Time Complexity	Space Complexity
BFS (adjacency list)	O(V + E)	O(V)
DFS (adjacency list)	O(V + E)	O(V)
Dijkstra (binary heap)	O((V + E) log V)	O(V)
Add node	O(1)	O(1)
Remove node	O(V + E)	O(1)
Add edge	O(1)	O(1)
Where V = number of vertices, E = number of edges

Graph Types Comparison
Feature	Directed	Undirected	Weighted
Edge direction	Yes	No	Yes
Edge weights	Optional	Optional	Required
Can have cycles	Yes	Yes	Yes
Degree calculation	In/Out degree	Degree	In/Out degree
Suitable for	Flow networks	Social networks	Road networks
Troubleshooting
Issue: JSON file not saving
Solution: Ensure the data directory exists. The application creates it automatically.

Issue: Import errors in VS Code
Solution: Create all __init__.py files or add workspace root to Python path.

Issue: Dijkstra not working on negative weights
Note: Dijkstra's algorithm doesn't work with negative edge weights. Use only positive weights.

Issue: BFS/DFS not visiting all nodes
Solution: The graph might be disconnected. Use traverse_all() method to visit all components.

Future Improvements
Add Bellman-Ford algorithm for negative weights

Implement A* algorithm for heuristic search

Add graph visualization using matplotlib

Support for edge weights modification

Add cycle detection algorithms

Implement topological sorting

Add minimum spanning tree (Prim's/Kruskal's)

Export graphs to DOT format (Graphviz)

Add graph metrics (diameter, centrality)

License
This project is created for educational purposes as part of a course assignment.

Author
Your Name

GitHub: [Your GitHub Username]

Course: Final Project

Version History
1.0.0 - Initial release with core functionality

Directed, undirected, and weighted graphs

BFS and DFS traversals

Dijkstra's shortest path

Factory pattern implementation

JSON storage

Full test suite