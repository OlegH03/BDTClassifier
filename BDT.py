from graphviz import Digraph
from enum import Enum

class NodeType(Enum):
    INTERNAL = "INTERNAL"
    LEAF = "LEAF"

nodeList = list()
edgeList = list()

def grow(startingNode, setA, setB, featureList, featureIndex=0):
    # Keine Features mehr: Mehrheitsentscheidung
    if featureIndex == len(featureList):
        label = 0 if len(setA) >= len(setB) else 1
        nodeList.append((startingNode, NodeType.LEAF, label))
        return
    
    # Reine Klasse: direktes Blatt
    if len(setA) == 0:
        nodeList.append((startingNode, NodeType.LEAF, 1))
        return
    elif len(setB) == 0:
        nodeList.append((startingNode, NodeType.LEAF, 0))
        return

    observedFeature = featureList[featureIndex]
    nodeList.append((startingNode, NodeType.INTERNAL, observedFeature))

    setA0, setA1 = [], []
    setB0, setB1 = [], []

    for sample in setA:
        if sample[featureIndex] == '0':
            setA0.append(sample)
        else:
            setA1.append(sample)

    for sample in setB:
        if sample[featureIndex] == '0':
            setB0.append(sample)
        else:
            setB1.append(sample)

    childNode0 = f"{startingNode}_0"
    childNode1 = f"{startingNode}_1"

    edgeList.append((startingNode, childNode0, 0))
    grow(childNode0, setA0, setB0, featureList, featureIndex + 1)
    
    edgeList.append((startingNode, childNode1, 1))
    grow(childNode1, setA1, setB1, featureList, featureIndex + 1)

def visualize_bdt(nodeList, edgeList):
    dot = Digraph(comment="Binary Decision Tree")

    for node in nodeList:
        node_name = node[0]
        node_type = node[1]

        if node_type.value == "INTERNAL":
            tested_feature = node[2]
            label = f"Test: {tested_feature}"
            dot.node(node_name, label=label, fillcolor="lightblue", style="filled")
        elif node_type.value == "LEAF":
            class_value = str(node[2])
            label = f"Class: {class_value}"
            dot.node(node_name, label=label, fillcolor="lightgreen", shape="ellipse", style="filled")
    
    for edge in edgeList:
        source_node, target_node, edge_label = edge
        dot.edge(source_node, target_node, label=str(edge_label))

    return dot.render("bdt", view=True, format="png")

def main():
    global nodeList, edgeList
    nodeList = []
    edgeList = []

    print("Which features does the data observe?")
    featureList = list(input("> ").split())

    print("Let A be the set of samples, that should be classified as 0 and B the set of samples, that should be classified as 1")
    print("How many samples of A are there?")
    sampleAAmount = int(input("> "))

    print("How many samples of B are there?")
    sampleBAmount = int(input("> "))

    print("Give me starting node")
    startingNode = input("> ")

    print("Give me the Set, that should be classified as 0 (e.g.: 10110):")
    setA = []
    for _ in range(sampleAAmount):
        setA.append(tuple(input("> ")))

    print("Give me the Set, that should be classified as 1 (e.g.: 10110):")
    setB = []
    for _ in range(sampleBAmount):
        setB.append(tuple(input("> ")))

    grow(startingNode, setA, setB, featureList, 0)
    visualize_bdt(nodeList, edgeList)

if __name__ == "__main__":
    main()