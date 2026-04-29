from typing import Tuple, Optional

class GraphValidators:
    """Validation utilities for graph operations"""
    
    @staticmethod
    def validate_node_id(node_id: str) -> bool:
        """Validate node ID format"""
        if not node_id or not node_id.strip():
            print("Error: Node ID cannot be empty!")
            return False
        if len(node_id) > 50:
            print("Error: Node ID too long (max 50 characters)!")
            return False
        # Allow letters, numbers, underscore, hyphen
        import re
        if not re.match(r'^[a-zA-Z0-9_-]+$', node_id):
            print("Error: Node ID can only contain letters, numbers, underscore and hyphen!")
            return False
        return True
    
    @staticmethod
    def validate_weight(weight_str: str, allow_negative: bool = False) -> Optional[float]:
        """Validate edge weight"""
        try:
            weight = float(weight_str)
            if not allow_negative and weight < 0:
                print("Error: Weight cannot be negative for this graph type!")
                return None
            if weight > 1e6:
                print("Error: Weight too large (max 1,000,000)!")
                return None
            return weight
        except ValueError:
            print("Error: Please enter a valid number!")
            return None
    
    @staticmethod
    def validate_graph_type(graph_type: str) -> bool:
        """Validate graph type selection"""
        valid_types = ['directed', 'undirected', 'weighted']
        if graph_type.lower() not in valid_types:
            print(f"Error: Invalid graph type. Choose from: {', '.join(valid_types)}")
            return False
        return True