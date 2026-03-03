import json
import sys
import collections

def analyze_graph(json_path):
    # 1. Load the Graph Data
    try:
        with open(json_path, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File {json_path} not found.")
        return

    nodes = data['node_features']
    edges = data['edge_index']
    type_map = data['type_mapping']
    
    # Reverse the map (ID -> Name) so we can read the output
    id_to_name = {v: k for k, v in type_map.items()}

    print(f"--- GRAPH ANALYSIS REPORT: {json_path} ---")
    
    # 2. Basic Structural Stats
    num_nodes = len(nodes)
    num_edges = len(edges)
    print(f"Structure:")
    print(f"  - Total Nodes: {num_nodes}")
    print(f"  - Total Edges: {num_edges}")
    
    # Validation: Is it a valid tree structure?
    # In a perfect tree, Edges = Nodes - 1
    if num_edges == num_nodes - 1:
        print("  - Topology: VALID TREE (Edges = Nodes - 1)")
    else:
        print(f"  - Topology: Irregular Graph (Diff: {num_edges - (num_nodes - 1)})")

    # 3. Branching Analysis (Average Out-Degree)
    # How many children does the average node have?
    parent_counts = collections.defaultdict(int)
    for src, tgt in edges:
        parent_counts[src] += 1
    
    # Avoid division by zero
    if num_nodes > 0:
        avg_branching = sum(parent_counts.values()) / num_nodes
        print(f"  - Avg Branching Factor: {avg_branching:.2f}")
    
    # 4. Semantic Analysis (Vocabulary)
    # What kind of nodes are most common?
    print("\nSemantic Content (Top 5 Node Types):")
    node_counts = collections.Counter(nodes)
    
    for type_id, count in node_counts.most_common(5):
        type_name = id_to_name.get(type_id, f"Unknown_ID_{type_id}")
        percentage = (count / num_nodes) * 100
        print(f"  - {type_name:<20} : {count} ({percentage:.1f}%)")

    # 5. Conclusion
    print("\nStatus:")
    if num_nodes > 0 and num_edges > 0:
        print("  [SUCCESS] Graph is populated and ready for ML Training.")
    else:
        print("  [FAILURE] Graph is empty.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python graph_analysis.py <graph_data.json>")
    else:
        analyze_graph(sys.argv[1])