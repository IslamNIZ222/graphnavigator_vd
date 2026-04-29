import heapq
from collections import deque
from typing import Dict, List, Tuple, Optional
from models.graph import Graph, DirectedGraph, WeightedGraph

class ShortestPath:
    """Shortest path algorithms"""
    
    @staticmethod
    def bfs_unweighted(graph: Graph, start_id: str, end_id: str) -> Tuple[List[str], float]:
        """BFS for unweighted graphs - returns (path, distance)"""
        if start_id not in graph._nodes or end_id not in graph._nodes:
            return [], float('inf')
        
        queue = deque([(start_id, [start_id], 0)])
        visited = {start_id}
        
        while queue:
            node_id, path, distance = queue.popleft()
            
            if node_id == end_id:
                return path, distance
            
            for neighbor in graph.get_neighbors(node_id):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor], distance + 1))
        
        return [], float('inf')
    
    @staticmethod
    def dijkstra(graph: Graph, start_id: str, end_id: str) -> Tuple[List[str], float]:
        """Dijkstra's algorithm for weighted graphs"""
        if not isinstance(graph, (DirectedGraph, WeightedGraph)):
            print("Warning: Graph is not weighted. Using unweighted BFS instead.")
            return ShortestPath.bfs_unweighted(graph, start_id, end_id)
        
        if start_id not in graph._nodes or end_id not in graph._nodes:
            return [], float('inf')
        
        # Priority queue: (distance, node, path)
        pq = [(0, start_id, [start_id])]
        distances = {node_id: float('inf') for node_id in graph._nodes}
        distances[start_id] = 0
        
        while pq:
            current_dist, current_node, path = heapq.heappop(pq)
            
            if current_node == end_id:
                return path, current_dist
            
            if current_dist > distances[current_node]:
                continue
            
            for neighbor in graph.get_neighbors(current_node):
                weight = graph.get_edge_weight(current_node, neighbor)
                if weight is None:
                    continue
                
                distance = current_dist + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor, path + [neighbor]))
        
        return [], float('inf')
    
    @staticmethod
    def find_all_paths(graph: Graph, start_id: str, end_id: str, max_depth: int = 10) -> List[List[str]]:
        """Find all paths between two nodes (limited by max_depth)"""
        if start_id not in graph._nodes or end_id not in graph._nodes:
            return []
        
        all_paths = []
        
        def dfs(current: str, path: List[str], depth: int):
            if depth > max_depth:
                return
            
            if current == end_id:
                all_paths.append(path.copy())
                return
            
            for neighbor in graph.get_neighbors(current):
                if neighbor not in path:  # Avoid cycles
                    path.append(neighbor)
                    dfs(neighbor, path, depth + 1)
                    path.pop()
        
        dfs(start_id, [start_id], 0)
        return all_paths