from typing import Dict, Type
from models.graph import Graph, DirectedGraph, UndirectedGraph, WeightedGraph

class GraphFactory:
    """Factory pattern for creating different graph types"""
    
    _graph_types: Dict[str, Type[Graph]] = {
        'directed': DirectedGraph,
        'undirected': UndirectedGraph,
        'weighted': WeightedGraph
    }
    
    @classmethod
    def create_graph(cls, graph_type: str) -> Graph:
        """Create a graph of specified type"""
        graph_type_lower = graph_type.lower()
        if graph_type_lower not in cls._graph_types:
            raise ValueError(f"Unknown graph type: {graph_type}. Available types: {list(cls._graph_types.keys())}")
        
        return cls._graph_types[graph_type_lower]()
    
    @classmethod
    def register_graph_type(cls, name: str, graph_class: Type[Graph]):
        """Register a new graph type dynamically"""
        cls._graph_types[name.lower()] = graph_class
    
    @classmethod
    def get_available_types(cls) -> list:
        """Get list of available graph types"""
        return list(cls._graph_types.keys())