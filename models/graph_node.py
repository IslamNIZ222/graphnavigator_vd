from typing import Any, Dict, Optional

class GraphNode:
    """Represents a node/vertex in the graph"""
    
    def __init__(self, node_id: str, data: Any = None):
        self._id = node_id
        self._data = data if data is not None else {}
        self._visited = False
    
    @property
    def id(self) -> str:
        return self._id
    
    @property
    def data(self) -> Dict:
        return self._data
    
    @data.setter
    def data(self, value: Dict):
        self._data = value
    
    @property
    def visited(self) -> bool:
        return self._visited
    
    @visited.setter
    def visited(self, value: bool):
        self._visited = value
    
    def add_property(self, key: str, value: Any):
        """Add additional property to node"""
        self._data[key] = value
    
    def reset_visited(self):
        """Reset visited flag for new searches"""
        self._visited = False
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self._id,
            'data': self._data
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'GraphNode':
        """Create node from dictionary"""
        node = cls(data['id'], data.get('data', {}))
        return node
    
    def __str__(self) -> str:
        return f"Node({self._id})"
    
    def __hash__(self):
        return hash(self._id)
    
    def __eq__(self, other):
        if isinstance(other, GraphNode):
            return self._id == other._id
        return False