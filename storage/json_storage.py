import json
import os
from typing import Dict, Optional
from models.graph import Graph
from factories.graph_factory import GraphFactory

class JSONStorage:
    """Handle JSON save/load operations for graphs"""
    
    def __init__(self, filename: str = "data/graph.json"):
        # Получаем абсолютный путь к файлу
        current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.filename = os.path.join(current_dir, filename)
        print(f"DEBUG: Storage will use file: {self.filename}")  # Отладка
        self._ensure_directory()
    
    def _ensure_directory(self):
        """Ensure data directory exists"""
        directory = os.path.dirname(self.filename)
        print(f"DEBUG: Directory path: {directory}")  # Отладка
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        else:
            print(f"DEBUG: Directory already exists or path is empty")
    
    def save_graph(self, graph: Graph) -> bool:
        """Save graph to JSON file"""
        try:
            data = graph.to_dict()
            print(f"DEBUG: Saving data: {data.keys()}")  # Отладка
            
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            
            print(f"SUCCESS: Graph saved to {self.filename}")
            
            # Проверяем, существует ли файл
            if os.path.exists(self.filename):
                file_size = os.path.getsize(self.filename)
                print(f"DEBUG: File created. Size: {file_size} bytes")
                print(f"DEBUG: Full path: {os.path.abspath(self.filename)}")
            else:
                print(f"ERROR: File was not created!")
            
            return True
        except Exception as e:
            print(f"Error saving graph: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def load_graph(self) -> Optional[Graph]:
        """Load graph from JSON file"""
        print(f"DEBUG: Looking for file: {self.filename}")  # Отладка
        
        if not os.path.exists(self.filename):
            print(f"File {self.filename} does not exist yet.")
            return None
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print(f"Loaded graph data with {len(data.get('nodes', {}))} nodes")
            
            graph_type = data.get('type', 'DirectedGraph')
            type_map = {
                'DirectedGraph': 'directed',
                'UndirectedGraph': 'undirected',
                'WeightedGraph': 'weighted'
            }
            
            graph = GraphFactory.create_graph(type_map.get(graph_type, 'directed'))
            
            # Load nodes
            for node_id, node_data in data.get('nodes', {}).items():
                graph.add_node(node_id)
            
            # Load edges
            for from_id, edges in data.get('edges', {}).items():
                for to_id, weight in edges.items():
                    graph.add_edge(from_id, to_id, weight)
            
            print(f"Graph loaded successfully!")
            return graph
        except Exception as e:
            print(f"Error loading graph: {e}")
            import traceback
            traceback.print_exc()
            return None