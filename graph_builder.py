import json
import sys
import os

class GraphBuilder:
    def __init__(self):
        self.node_type_map = {}  # Maps "if_statement" -> 1, "return" -> 2
        self.next_type_id = 0
        self.nodes = []          # List of node features (integers)
        self.edges = []          # List of [source, target] pairs
        self.global_node_count = 0

    def get_type_id(self, type_str):
        """Assigns a unique integer to every node type string."""
        if type_str not in self.node_type_map:
            self.node_type_map[type_str] = self.next_type_id
            self.next_type_id += 1
        return self.node_type_map[type_str]

    def build_graph(self, json_filepath, output_filepath):
        # 1. Load JSON AST
        if not os.path.exists(json_filepath):
            print(f"Error: {json_filepath} not found.")
            return

        with open(json_filepath, 'r') as f:
            ast_root = json.load(f)

        # 2. Reset Graph Data
        self.nodes = []
        self.edges = []
        self.global_node_count = 0
        
        # 3. Recursive Traversal
        self._traverse(ast_root)

        # 4. Save Graph Data
        graph_data = {
            "num_nodes": len(self.nodes),
            "num_edges": len(self.edges),
            "node_features": self.nodes,  # These are the integers representing types
            "edge_index": self.edges,     # Adjacency list [[0,1], [1,2]...]
            "type_mapping": self.node_type_map # Save the map to decode later
        }

        with open(output_filepath, 'w') as f:
            json.dump(graph_data, f, indent=2)
        
        print(f"Graph built successfully! Saved to {output_filepath}")
        print(f"Stats: {len(self.nodes)} Nodes, {len(self.edges)} Edges.")

    def _traverse(self, node):
        """Recursively visits nodes to build the graph."""
        # A. Assign ID to current node
        current_id = self.global_node_count
        self.global_node_count += 1

        # B. Get Feature (Type ID)
        type_str = node.get("type", "unknown")
        type_id = self.get_type_id(type_str)
        self.nodes.append(type_id)

        # C. Process Children (Create Edges)
        if "children" in node:
            for child in node["children"]:
                # Recursively get child ID (this will increment global_node_count)
                child_id = self.global_node_count
                
                # Add Edge: Parent -> Child
                self.edges.append([current_id, child_id])
                
                # Continue traversal
                self._traverse(child)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python graph_builder.py <input_ast.json> <output_graph.json>")
    else:
        builder = GraphBuilder()
        builder.build_graph(sys.argv[1], sys.argv[2])