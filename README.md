# Semantic Code Representation and Similarity Detection

## Overview
This project focuses on detecting semantic similarity between programs using Abstract Syntax Trees (ASTs) and Graph Neural Networks (GNNs). Instead of relying on textual or syntactic comparison, it learns behavior-aware embeddings that capture the true logic of source code.

## Motivation
Traditional clone detection methods fail when programs are syntactically different but logically equivalent. This system aims to detect semantic clones, vulnerability reuse, and malware variants by analyzing structural program representations.

## Approach
1. Parse source code into ASTs  
2. Convert ASTs into graph representations  
3. Train GNN models to generate semantic embeddings  
4. Compare embeddings using similarity metrics  

## Tech Stack
- Python  
- Tree-sitter  
- PyTorch  
- PyTorch Geometric  

## Applications
- Vulnerability clone detection  
- Malware variant identification  
- Code plagiarism detection  

---
Author: D.M.S.S. Saranya  
Roll No: 24CSB0A22
