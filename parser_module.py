import tree_sitter_cpp as tscpp
from tree_sitter import Language, Parser
import json
import sys
import os

class ASTParser:
    def __init__(self):
        # Initialize the parser with C++ grammar
        # Note: tree-sitter-cpp must be installed via pip
        self.parser = Parser(Language(tscpp.language()))

    def parse_file(self, input_filepath, output_filepath):
        """
        Reads a C++ file, parses it, and saves the AST to a JSON file.
        """
        if not os.path.exists(input_filepath):
            print(f"Error: File '{input_filepath}' not found.")
            return

        # Read the C++ file
        try:
            with open(input_filepath, 'r', encoding='utf-8') as f:
                code_str = f.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            return

        # Parse the code
        ast_dict = self.parse_code(code_str)

        # Save to JSON
        try:
            with open(output_filepath, 'w', encoding='utf-8') as f:
                json.dump(ast_dict, f, indent=2)
            print(f"Success! AST saved to '{output_filepath}'")
        except Exception as e:
            print(f"Error writing JSON: {e}")

    def parse_code(self, source_code_str):
        # Tree-sitter expects bytes
        code_bytes = bytes(source_code_str, "utf8")
        tree = self.parser.parse(code_bytes)
        return self._node_to_dict(tree.root_node, code_bytes)

    def _node_to_dict(self, node, code_bytes):
        """Recursive function to convert Tree-sitter node to dictionary."""
        node_dict = {
            "type": node.type,
            # Capture the actual text content ONLY if it's a leaf node (no children)
            "value": code_bytes[node.start_byte : node.end_byte].decode("utf8") if len(node.children) == 0 else None,
            "children": []
        }

        for child in node.children:
            node_dict["children"].append(self._node_to_dict(child, code_bytes))

        return node_dict

if __name__ == "__main__":
    # Check for correct command line arguments
    if len(sys.argv) != 3:
        print("Usage: python parser_module.py <input_file.cpp> <output_file.json>")
        print("Example: python parser_module.py test1.cpp output1.json")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        
        parser = ASTParser()
        parser.parse_file(input_file, output_file)