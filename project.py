import numpy as np
import math

metric = input("choose your metric : s for single linke , c for complete linke , a for avrage link : ")
data = input("choose you data: c for compound , f for flame , j for jain , s for spiral : ")

def get_vec(file: str ) :
    with open(file, "r") as f:
        content = f.readlines()
    vec = []
    for line in content:
        line = line.replace("\n", "")
        if line:
            vec.append(list(map(float, line.split("\t")[:2])))
    return vec

if data == "c":
    A = get_vec('Compound.txt')
elif data == "f" :
    A =  get_vec('flame.txt')
elif data == "j" :
    A = get_vec('jain.txt')
elif data == "s" :
    A = get_vec('spiral.txt')
else :
    raise TypeError

def single_link_distance(c1,c2):
    list_of_distance = []
    for point1 in c1 :
        for point2 in c2:
            point1 = np.array(point1)
            point2 = np.array(point2)
            list_of_distance.append(np.linalg.norm(point1 - point2))
    return min(list_of_distance)

def complete_link_distance(c1,c2):
    list_of_distance = []
    for point1 in c1 :
        for point2 in c2:
            point1 = np.array(point1)
            point2 = np.array(point2)
            list_of_distance.append(np.linalg.norm(point1 - point2))
    return max(list_of_distance)

def average_link_distance(c1,c2):
    list_of_distance = []
    for point1 in c1 :
        for point2 in c2:
            point1 = np.array(point1)
            point2 = np.array(point2)
            list_of_distance.append(np.linalg.norm(point1 - point2))
    return (sum(list_of_distance))/(len(c1)*len(c2))
                                    
if metric == "s":
    distance_metric = single_link_distance
elif metric =="c":
    distance_metric = complete_link_distance
elif metric == "a":
    distance_metric = average_link_distance
else :
    raise TypeError

class BinaryTree:
    class Node:
        def __init__(self,val):
            self.parent= None
            self.left= None
            self.right= None
            self.element = val
    def __init__(self,value):
        self.root= self.Node(value)

def merge(tree1,tree2):
    new_root = BinaryTree.Node(tree1.root.element + tree2.root.element)
    tree1.root.parent = new_root
    tree2.root.parent = new_root
    new_root.left = tree1.root
    new_root.right = tree2.root
    tree1.root = new_root
    return tree1

new_list = []
for element in A:
        new_list.append(BinaryTree([element]))   
X = new_list
for stage in range(len(X)-1):
    list_of_distances_between_clusters = []
    for i in range(len(X)-1):
        for j in range(i+1,len(X)):
            list_of_distances_between_clusters.append([distance_metric(X[i].root.element,X[j].root.element),i,j])
    min_distance = min(list_of_distances_between_clusters)
    new = merge(X[min_distance[1]],X[min_distance[2]])    
    if min_distance[1]>min_distance[2]:
        X.pop(min_distance[1])
        X.pop(min_distance[2])
    else:
        X.pop(min_distance[2])
        X.pop(min_distance[1])
    X.append(new)
Dendrogram_tree = X[0]

cost = 0   
summ = 0
for i in range(len(A)):
    for j in range(i+1,len(A)):
        x = np.array(A[i])
        y = np.array(A[j])
        n = np.linalg.norm(x-y)
        summ += n
delta = (summ/len(A))**2

def w(x,y):
    x = np.array(x)
    y = np.array(y)
    return math.exp(n**2 /(-2*(delta**2)))

for i in range(len(A)):
    for j in range(i+1,len(A)):
        current_node = Dendrogram_tree.root
        flag = True
        while flag :
            if A[i] in current_node.right.element and A[j] in current_node.right.element:
                current_node = current_node.right
            if A[i] in current_node.left.element and A[j] in current_node.left.element:
                current_node = current_node.left
            else:
                flag = False
        cost += len(current_node.element) * w(A[i],A[j])
print(cost)   






    
    