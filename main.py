#!/usr/bin/env python3
"""
Graph Navigator - Console application for graph operations
Author: [Your Name]
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.graph import DirectedGraph, UndirectedGraph, WeightedGraph
from factories.graph_factory import GraphFactory
from algorithms.traversals import GraphTraversals
from algorithms.shortest_path import ShortestPath
from storage.json_storage import JSONStorage
from utils.validators import GraphValidators

class GraphNavigator:
    """Main application controller"""
    
    def __init__(self):
        self.graph = None
        self.storage = JSONStorage()
    
    def run(self):
        """Main application loop"""
        self.print_welcome()
        self.create_or_load_graph()
        
        while True:
            self.print_menu()
            choice = input("\nChoose option (1-11): ").strip()
            
            if choice == '1':
                self.add_node()
            elif choice == '2':
                self.remove_node()
            elif choice == '3':
                self.add_edge()
            elif choice == '4':
                self.remove_edge()
            elif choice == '5':
                self.display_graph()
            elif choice == '6':
                self.bfs_traversal()
            elif choice == '7':
                self.dfs_traversal()
            elif choice == '8':
                self.shortest_path()
            elif choice == '9':
                self.save_graph()
            elif choice == '10':
                self.load_graph()
            elif choice == '11':
                if self.save_before_exit():
                    print("Goodbye!")
                    break
            else:
                print("Invalid choice! Please select 1-11.")
    
    def print_welcome(self):
        print("=" * 60)
        print("GRAPH NAVIGATOR - Explore Graphs with BFS, DFS & Dijkstra")
        print("=" * 60)
    
    def print_menu(self):
        print("\n" + "-" * 60)
        print("MENU:")
        print("1. Add node")
        print("2. Remove node")
        print("3. Add edge")
        print("4. Remove edge")
        print("5. Display graph")
        print("6. BFS Traversal")
        print("7. DFS Traversal")
        print("8. Find shortest path")
        print("9. Save graph to JSON")
        print("10. Load graph from JSON")
        print("11. Exit")
        print("-" * 60)
    
    def create_or_load_graph(self):
        """Create new graph or load existing"""
        choice = input("Create new graph (1) or load existing (2)? ").strip()
        
        if choice == '2':
            self.load_graph()
            if self.graph:
                return
        
        # Create new graph
        print("\nAvailable graph types:", GraphFactory.get_available_types())
        while True:
            graph_type = input("Enter graph type: ").strip().lower()
            if GraphValidators.validate_graph_type(graph_type):
                try:
                    self.graph = GraphFactory.create_graph(graph_type)
                    print(f"Created new {graph_type} graph successfully!")
                    break
                except ValueError as e:
                    print(f"Error: {e}")
    
    def add_node(self):
        """Add a new node to the graph"""
        if not self.graph:
            print("No graph loaded! Please create or load a graph first.")
            return
        
        while True:
            node_id = input("Enter node ID: ").strip()
            if GraphValidators.validate_node_id(node_id):
                if self.graph.add_node(node_id):
                    print(f"Node '{node_id}' added successfully!")
                    break
                else:
                    print(f"Node '{node_id}' already exists!")
    
    def remove_node(self):
        """Remove a node from the graph"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        node_id = input("Enter node ID to remove: ").strip()
        if self.graph.remove_node(node_id):
            print(f"Node '{node_id}' removed successfully!")
        else:
            print(f"Node '{node_id}' not found!")
    
    def add_edge(self):
        """Add an edge between nodes"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        from_id = input("Enter source node ID: ").strip()
        to_id = input("Enter target node ID: ").strip()
        
        if from_id not in [n.id for n in self.graph.get_all_nodes()]:
            print(f"Node '{from_id}' not found!")
            return
        if to_id not in [n.id for n in self.graph.get_all_nodes()]:
            print(f"Node '{to_id}' not found!")
            return
        
        weight = 1.0
        if isinstance(self.graph, WeightedGraph):
            while True:
                weight_str = input("Enter edge weight: ").strip()
                w = GraphValidators.validate_weight(weight_str, allow_negative=False)
                if w is not None:
                    weight = w
                    break
        
        if self.graph.add_edge(from_id, to_id, weight):
            print(f"Edge added: {from_id} -> {to_id} (weight: {weight})")
        else:
            print("Failed to add edge!")
    
    def remove_edge(self):
        """Remove an edge between nodes"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        from_id = input("Enter source node ID: ").strip()
        to_id = input("Enter target node ID: ").strip()
        
        if self.graph.remove_edge(from_id, to_id):
            print(f"Edge removed: {from_id} -> {to_id}")
        else:
            print("Edge not found!")
    
    def display_graph(self):
        """Display graph information"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        print(f"\nGraph Type: {self.graph.__class__.__name__}")
        nodes = self.graph.get_all_nodes()
        print(f"Nodes ({len(nodes)}): {', '.join([n.id for n in nodes])}")
        
        print("\nEdges:")
        edges_found = False
        for node in nodes:
            neighbors = self.graph.get_neighbors(node.id)
            for neighbor in neighbors:
                weight = self.graph.get_edge_weight(node.id, neighbor)
                weight_str = f" [weight: {weight}]" if weight != 1.0 else ""
                print(f"  {node.id} -> {neighbor}{weight_str}")
                edges_found = True
        
        if not edges_found:
            print("  No edges")
    
    def bfs_traversal(self):
        """Perform BFS traversal"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        nodes = [n.id for n in self.graph.get_all_nodes()]
        if not nodes:
            print("Graph is empty!")
            return
        
        print(f"\nAvailable nodes: {', '.join(nodes)}")
        start = input("Enter starting node: ").strip()
        
        if start not in nodes:
            print(f"Node '{start}' not found!")
            return
        
        traversal = GraphTraversals.bfs(self.graph, start)
        print(f"\nBFS Traversal from '{start}': {' -> '.join(traversal)}")
    
    def dfs_traversal(self):
        """Perform DFS traversal"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        nodes = [n.id for n in self.graph.get_all_nodes()]
        if not nodes:
            print("Graph is empty!")
            return
        
        print(f"\nAvailable nodes: {', '.join(nodes)}")
        start = input("Enter starting node: ").strip()
        
        if start not in nodes:
            print(f"Node '{start}' not found!")
            return
        
        traversal = GraphTraversals.dfs_iterative(self.graph, start)
        print(f"\nDFS Traversal from '{start}': {' -> '.join(traversal)}")
    
    def shortest_path(self):
        """Find shortest path between two nodes"""
        if not self.graph:
            print("No graph loaded!")
            return
        
        nodes = [n.id for n in self.graph.get_all_nodes()]
        if len(nodes) < 2:
            print("Need at least 2 nodes for path finding!")
            return
        
        print(f"\nAvailable nodes: {', '.join(nodes)}")
        start = input("Enter start node: ").strip()
        end = input("Enter end node: ").strip()
        
        if start not in nodes:
            print(f"Node '{start}' not found!")
            return
        if end not in nodes:
            print(f"Node '{end}' not found!")
            return
        
        if isinstance(self.graph, WeightedGraph):
            path, distance = ShortestPath.dijkstra(self.graph, start, end)
        else:
            path, distance = ShortestPath.bfs_unweighted(self.graph, start, end)
        
        if path:
            print(f"\nShortest path: {' -> '.join(path)}")
            print(f"Distance: {distance}")
        else:
            print(f"No path found from '{start}' to '{end}'!")
    
    def save_graph(self):
        """Save graph to JSON"""
        if not self.graph:
            print("No graph to save!")
            return
        
        if self.storage.save_graph(self.graph):
            print("Graph saved successfully!")
        else:
            print("Failed to save graph!")
    
    def load_graph(self):
        """Load graph from JSON"""
        graph = self.storage.load_graph()
        if graph:
            self.graph = graph
            print("Graph loaded successfully!")
            self.display_graph()
        else:
            print("No saved graph found or error loading!")
    
    def save_before_exit(self) -> bool:
        """Ask to save before exit"""
        if self.graph and len(self.graph.get_all_nodes()) > 0:
            choice = input("Save graph before exit? (y/n): ").strip().lower()
            if choice == 'y':
                self.save_graph()
        return True

def main():
    app = GraphNavigator()
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")

if __name__ == "__main__":
    main()