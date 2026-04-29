from collections import deque
from typing import List, Callable, Optional, Set
from models.graph import Graph

class GraphTraversals:
    """BFS and DFS algorithms"""
    
    @staticmethod
    def bfs(graph: Graph, start_id: str) -> List[str]:
        """Breadth-First Search traversal"""
        if start_id not in graph._nodes:
            return []
        
        visited = set()
        queue = deque([start_id])
        traversal_order = []
        
        while queue:
            node_id = queue.popleft()
            if node_id not in visited:
                visited.add(node_id)
                traversal_order.append(node_id)
                
                # Add unvisited neighbors to queue
                for neighbor in graph.get_neighbors(node_id):
                    if neighbor not in visited:
                        queue.append(neighbor)
        
        return traversal_order
    
    @staticmethod
    def dfs_iterative(graph: Graph, start_id: str) -> List[str]:
        """Depth-First Search traversal (iterative)"""
        if start_id not in graph._nodes:
            return []
        
        visited = set()
        stack = [start_id]
        traversal_order = []
        
        while stack:
            node_id = stack.pop()
            if node_id not in visited:
                visited.add(node_id)
                traversal_order.append(node_id)
                
                # Add neighbors to stack in reverse order for natural DFS
                neighbors = graph.get_neighbors(node_id)
                for neighbor in reversed(neighbors):
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return traversal_order
    
    @staticmethod
    def dfs_recursive(graph: Graph, start_id: str, visited: Optional[Set[str]] = None) -> List[str]:
        """Depth-First Search traversal (recursive)"""
        if start_id not in graph._nodes:
            return []
        
        if visited is None:
            visited = set()
        
        visited.add(start_id)
        traversal_order = [start_id]
        
        for neighbor in graph.get_neighbors(start_id):
            if neighbor not in visited:
                traversal_order.extend(GraphTraversals.dfs_recursive(graph, neighbor, visited))
        
        return traversal_order
    
    @staticmethod
    def traverse_all(graph: Graph, algorithm: str = 'bfs') -> List[str]:
        """Traverse entire graph (handles disconnected components)"""
        all_nodes = [node.id for node in graph.get_all_nodes()]
        if not all_nodes:
            return []
        
        visited_all = set()
        full_traversal = []
        
        for node_id in all_nodes:
            if node_id not in visited_all:
                if algorithm.lower() == 'bfs':
                    component = GraphTraversals.bfs(graph, node_id)
                elif algorithm.lower() == 'dfs':
                    component = GraphTraversals.dfs_iterative(graph, node_id)
                else:
                    raise ValueError(f"Unknown algorithm: {algorithm}")
                
                full_traversal.extend(component)
                visited_all.update(component)
        
        return full_traversal