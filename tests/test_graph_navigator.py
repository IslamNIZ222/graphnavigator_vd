#!/usr/bin/env python3
"""
Test suite for Graph Navigator
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.graph import DirectedGraph, UndirectedGraph, WeightedGraph
from factories.graph_factory import GraphFactory
from algorithms.traversals import GraphTraversals
from algorithms.shortest_path import ShortestPath
from utils.validators import GraphValidators

def test_graph_creation():
    print("\nTest 1: Graph Creation")
    
    directed = GraphFactory.create_graph('directed')
    assert directed is not None
    assert directed.__class__.__name__ == 'DirectedGraph'
    
    undirected = GraphFactory.create_graph('undirected')
    assert undirected is not None
    
    weighted = GraphFactory.create_graph('weighted')
    assert weighted is not None
    
    print("OK: Graph creation tests passed!")

def test_node_operations():
    print("\nTest 2: Node Operations")
    graph = DirectedGraph()
    
    # Add nodes
    assert graph.add_node("A") == True
    assert graph.add_node("B") == True
    assert graph.add_node("A") == False  # Duplicate
    
    # Get nodes
    nodes = graph.get_all_nodes()
    assert len(nodes) == 2
    assert nodes[0].id == "A"
    
    # Remove node
    assert graph.remove_node("A") == True
    assert len(graph.get_all_nodes()) == 1
    assert graph.remove_node("X") == False  # Non-existent
    
    print("OK: Node operations tests passed!")

def test_edge_operations():
    print("\nTest 3: Edge Operations")
    graph = DirectedGraph()
    graph.add_node("A")
    graph.add_node("B")
    
    # Add edge
    assert graph.add_edge("A", "B", 5.0) == True
    assert graph.get_edge_weight("A", "B") == 5.0
    
    # Remove edge
    assert graph.remove_edge("A", "B") == True
    assert graph.get_edge_weight("A", "B") is None
    
    print("OK: Edge operations tests passed!")

def test_traversals():
    print("\nTest 4: Graph Traversals (BFS/DFS)")
    graph = DirectedGraph()
    
    # Create a simple graph
    for node in ["A", "B", "C", "D"]:
        graph.add_node(node)
    
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    graph.add_edge("C", "D")
    
    # BFS
    bfs_result = GraphTraversals.bfs(graph, "A")
    assert len(bfs_result) == 4
    assert bfs_result[0] == "A"
    
    # DFS
    dfs_result = GraphTraversals.dfs_iterative(graph, "A")
    assert len(dfs_result) == 4
    
    print("OK: Traversal tests passed!")

def test_shortest_path():
    print("\nTest 5: Shortest Path Algorithms")
    graph = WeightedGraph()
    
    for node in ["A", "B", "C", "D"]:
        graph.add_node(node)
    
    graph.add_edge("A", "B", 1.0)
    graph.add_edge("B", "C", 2.0)
    graph.add_edge("A", "C", 4.0)
    graph.add_edge("C", "D", 1.0)
    
    path, distance = ShortestPath.dijkstra(graph, "A", "D")
    assert path == ["A", "B", "C", "D"]
    assert distance == 4.0
    
    print("OK: Shortest path tests passed!")

def test_validators():
    print("\nTest 6: Input Validators")
    
    # Node ID validation
    assert GraphValidators.validate_node_id("Node1") == True
    assert GraphValidators.validate_node_id("") == False
    assert GraphValidators.validate_node_id("A" * 60) == False
    
    # Weight validation
    assert GraphValidators.validate_weight("5.5") == 5.5
    assert GraphValidators.validate_weight("-5", allow_negative=True) == -5.0
    assert GraphValidators.validate_weight("-5", allow_negative=False) is None
    assert GraphValidators.validate_weight("abc") is None
    
    print("OK: Validator tests passed!")

def test_edge_cases():
    print("\nTest 7: Edge Cases")
    graph = DirectedGraph()
    
    # Empty graph operations
    assert graph.get_neighbors("A") == []
    assert graph.remove_node("A") == False
    assert graph.get_edge_weight("A", "B") is None
    
    # BFS/DFS on empty graph
    assert GraphTraversals.bfs(graph, "A") == []
    assert GraphTraversals.dfs_iterative(graph, "A") == []
    
    # Path finding with missing nodes
    path, dist = ShortestPath.bfs_unweighted(graph, "A", "B")
    assert path == []
    assert dist == float