from typing import Dict, List, Set, Tuple, Optional, Any
from models.graph_node import GraphNode

class Graph:
    """Base graph class (abstract)"""
    
    def __init__(self):
        self._nodes: Dict[str, GraphNode] = {}
        self._adjacency: Dict[str, Dict[str, float]] = {}
    
    def add_node(self, node_id: str) -> bool:
        """Add a node to the graph"""
        if node_id in self._nodes:
            return False
        self._nodes[node_id] = GraphNode(node_id)
        self._adjacency[node_id] = {}
        return True
    
    def remove_node(self, node_id: str) -> bool:
        """Remove a node and all its edges"""
        if node_id not in self._nodes:
            return False
        
        # Remove all edges pointing to this node
        for other in self._adjacency:
            if node_id in self._adjacency[other]:
                del self._adjacency[other][node_id]
        
        # Remove the node and its edges
        del self._nodes[node_id]
        del self._adjacency[node_id]
        return True
    
    def add_edge(self, from_id: str, to_id: str, weight: float = 1.0) -> bool:
        """Add an edge - to be implemented by subclasses"""
        raise NotImplementedError
    
    def remove_edge(self, from_id: str, to_id: str) -> bool:
        """Remove an edge"""
        if from_id not in self._adjacency or to_id not in self._adjacency[from_id]:
            return False
        del self._adjacency[from_id][to_id]
        return True
    
    def get_neighbors(self, node_id: str) -> List[str]:
        """Get neighbors of a node"""
        if node_id not in self._adjacency:
            return []
        return list(self._adjacency[node_id].keys())
    
    def get_edge_weight(self, from_id: str, to_id: str) -> Optional[float]:
        """Get weight of an edge"""
        if from_id in self._adjacency and to_id in self._adjacency[from_id]:
            return self._adjacency[from_id][to_id]
        return None
    
    def get_all_nodes(self) -> List[GraphNode]:
        """Get all nodes"""
        return list(self._nodes.values())
    
    def get_node(self, node_id: str) -> Optional[GraphNode]:
        """Get node by ID"""
        return self._nodes.get(node_id)
    
    def reset_visited(self):
        """Reset visited flag for all nodes"""
        for node in self._nodes.values():
            node.reset_visited()
    
    def to_dict(self) -> Dict:
        """Convert graph to dictionary for JSON"""
        return {
            'type': self.__class__.__name__,
            'nodes': {nid: node.to_dict() for nid, node in self._nodes.items()},
            'edges': {
                from_id: {to_id: weight for to_id, weight in edges.items()}
                for from_id, edges in self._adjacency.items()
            }
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Graph':
        """Create graph from dictionary - to be implemented"""
        raise NotImplementedError


class DirectedGraph(Graph):
    """Directed graph implementation"""
    
    def add_edge(self, from_id: str, to_id: str, weight: float = 1.0) -> bool:
        """Add a directed edge"""
        if from_id not in self._nodes or to_id not in self._nodes:
            return False
        self._adjacency[from_id][to_id] = weight
        return True
    
    def get_out_degree(self, node_id: str) -> int:
        """Get out-degree of a node"""
        return len(self._adjacency.get(node_id, {}))
    
    def get_in_degree(self, node_id: str) -> int:
        """Get in-degree of a node"""
        count = 0
        for edges in self._adjacency.values():
            if node_id in edges:
                count += 1
        return count
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'DirectedGraph':
        """Create directed graph from dictionary"""
        graph = cls()
        # Add nodes
        for node_id, node_data in data.get('nodes', {}).items():
            graph.add_node(node_id)
            if 'data' in node_data:
                graph.get_node(node_id).data = node_data['data']
        
        # Add edges
        for from_id, edges in data.get('edges', {}).items():
            for to_id, weight in edges.items():
                graph.add_edge(from_id, to_id, weight)
        
        return graph
    
    def __str__(self) -> str:
        return f"DirectedGraph with {len(self._nodes)} nodes and {sum(len(e) for e in self._adjacency.values())} edges"


class UndirectedGraph(Graph):
    """Undirected graph implementation"""
    
    def add_edge(self, from_id: str, to_id: str, weight: float = 1.0) -> bool:
        """Add an undirected edge (both directions)"""
        if from_id not in self._nodes or to_id not in self._nodes:
            return False
        self._adjacency[from_id][to_id] = weight
        self._adjacency[to_id][from_id] = weight
        return True
    
    def get_degree(self, node_id: str) -> int:
        """Get degree of a node"""
        return len(self._adjacency.get(node_id, {}))
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'UndirectedGraph':
        """Create undirected graph from dictionary"""
        graph = cls()
        # Add nodes
        for node_id, node_data in data.get('nodes', {}).items():
            graph.add_node(node_id)
            if 'data' in node_data:
                graph.get_node(node_id).data = node_data['data']
        
        # Add edges
        for from_id, edges in data.get('edges', {}).items():
            for to_id, weight in edges.items():
                if from_id < to_id:  # Add each edge only once
                    graph.add_edge(from_id, to_id, weight)
        
        return graph
    
    def __str__(self) -> str:
        return f"UndirectedGraph with {len(self._nodes)} nodes and {sum(len(e) for e in self._adjacency.values()) // 2} edges"


class WeightedGraph(DirectedGraph):
    """Weighted graph extends DirectedGraph with weight validation"""
    
    def add_edge(self, from_id: str, to_id: str, weight: float = 1.0) -> bool:
        """Add a weighted edge with validation"""
        if weight < 0:
            raise ValueError("Weight cannot be negative for Dijkstra's algorithm")
        return super().add_edge(from_id, to_id, weight)
    
    def __str__(self) -> str:
        total_weight = sum(weight for edges in self._adjacency.values() 
                          for weight in edges.values())
        return f"WeightedGraph with {len(self._nodes)} nodes, {sum(len(e) for e in self._adjacency.values())} edges, total weight: {total_weight}"