import json
import sys
import collections
import networkx as nx
import statistics

def analyze_graph(json_path, report_path="analysis_report.txt"):
    # 1. Load Data
    try:
        with open(json_path, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File {json_path} not found.")
        return

    nodes = data['node_features']
    edges = data['edge_index']
    type_map = data['type_mapping']
    id_to_name = {v: k for k, v in type_map.items()}

    # 2. Build NetworkX Graph (Purely for calculation)
    G = nx.DiGraph()
    for i, feature_id in enumerate(nodes):
        full_name = id_to_name.get(feature_id, f"ID_{feature_id}")
        G.add_node(i, type_name=full_name)
    
    G.add_edges_from(edges)

    # --- PREPARE DATA FOR FILE ---
    lines = []
    lines.append(f"==================================================")
    lines.append(f"   AST GRAPH ANALYSIS REPORT")
    lines.append(f"   Input File: {json_path}")
    lines.append(f"==================================================\n")

    # SECTION 1: TOPOLOGY
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    density = nx.density(G)
    
    lines.append(f"1. TOPOLOGICAL STRUCTURE")
    lines.append(f"------------------------")
    lines.append(f"Total Nodes:        {num_nodes}")
    lines.append(f"Total Edges:        {num_edges}")
    lines.append(f"Graph Density:      {density:.4f}")
    
    # Check if Tree/DAG
    if nx.is_directed_acyclic_graph(G):
        lines.append(f"Graph Type:         DAG (Directed Acyclic Graph) - Valid AST")
        # Depth Analysis
        try:
            # Assumes Node 0 is root
            path_lengths = nx.single_source_shortest_path_length(G, 0)
            max_depth = max(path_lengths.values())
            avg_depth = statistics.mean(path_lengths.values())
            lines.append(f"Tree Depth (Max):   {max_depth} layers")
            lines.append(f"Avg Node Depth:     {avg_depth:.2f} layers")
        except:
            lines.append(f"Tree Depth:         Could not calculate (Root undefined)")
    else:
        lines.append(f"Graph Type:         CYCLIC (Warning: Loops detected)")

    # SECTION 2: CONNECTIVITY & COMPLEXITY
    lines.append(f"\n2. COMPLEXITY METRICS")
    lines.append(f"------------------------")
    
    # Degree Calculations
    degrees = [d for n, d in G.degree()]
    out_degrees = [d for n, d in G.out_degree()]
    
    if len(degrees) > 0:
        avg_degree = statistics.mean(degrees)
        max_branching = max(out_degrees)
        
        lines.append(f"Avg Degree:         {avg_degree:.2f}")
        lines.append(f"Max Branching Factor: {max_branching}")
        
        # Identify "Hub" Nodes
        hub_node_id = out_degrees.index(max_branching)
        hub_type = G.nodes[hub_node_id]['type_name']
        lines.append(f"Most Complex Node:  Node {hub_node_id} ('{hub_type}') has {max_branching} children.")
    else:
        lines.append("Metrics:            N/A (Empty Graph)")

    # SECTION 3: SEMANTIC CONTENT
    lines.append(f"\n3. SEMANTIC VOCABULARY")
    lines.append(f"------------------------")
    
    leaf_nodes = [n for n in G.nodes() if G.out_degree(n) == 0]
    internal_nodes = num_nodes - len(leaf_nodes)
    
    if num_nodes > 0:
        leaf_ratio = (len(leaf_nodes) / num_nodes) * 100
        lines.append(f"Internal Nodes (Logic): {internal_nodes}")
        lines.append(f"Leaf Nodes (Data):      {len(leaf_nodes)} ({leaf_ratio:.1f}%)")
        
        lines.append(f"\nNode Type Distribution (Top 15):")
        node_counts = collections.Counter([data['type_name'] for n, data in G.nodes(data=True)])
        
        for type_name, count in node_counts.most_common(15):
            pct = (count / num_nodes) * 100
            lines.append(f"  - {type_name:<25} : {count:>3} ({pct:>5.1f}%)")

    # --- WRITE TO FILE ---
    try:
        with open(report_path, "w") as f:
            f.write("\n".join(lines))
        print(f"[SUCCESS] Report written to: {report_path}")
        
    except Exception as e:
        print(f"[ERROR] Could not save file: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python detailed_analysis.py <graph_data.json>")
    else:
        analyze_graph(sys.argv[1])