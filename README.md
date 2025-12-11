# Hierarchical Clustering (Single/Complete/Average Linkage)

This repository contains a Python implementation of agglomerative hierarchical clustering that builds a dendrogram-like binary tree while repeatedly merging the closest pair of clusters. It supports single-link, complete-link, and average-link distance metrics and runs on multiple 2D datasets loaded from `.txt` files. 

## Features
- Linkage options: single-link, complete-link, and average-link distance between clusters.  
- Dataset selector for several built-in datasets (Compound, Flame, Jain, Spiral) stored as text files.  
- Builds a binary-tree structure representing the hierarchical merges (dendrogram).  
- Computes and prints a final cost/score after constructing the dendrogram.

## Requirements
- Python 3.x
- NumPy (used for vector math and Euclidean distances)

Install dependency:

