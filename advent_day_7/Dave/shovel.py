#!/usr/bin/env python3
import sys
import re
import copy
from dataclasses import dataclass, field
from enum import Enum, auto
import matplotlib.pyplot as plt

class NodeType(Enum):
    AT = auto()
    FROM = auto()
    BETWEEN = auto()
    NONE = auto()


@dataclass
class Node:
    name: str = ''
    type: NodeType = NodeType.NONE
    x: int = -1
    y: int = -1
    name_first: str = ''
    first: "Node | None" = None
    name_second: str = ''
    second: "Node | Node" = None


def find_node(name: str, nodes: list[Node]) -> Node:
    for n in nodes:
        if name == n.name:
            return n
    return None
        

def main():

    pattern_at = re.compile(r'^(.+?)\s+is at\s+([+-]?\d+),([+-]?\d+)$')
    pattern_from = re.compile(r'^(.+?)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+(.+)$')
    pattern_between = re.compile(r'^(.+?)\s+is between\s+(.+?)\s+and\s+(.+)$')
    nodes = []
    xx = []
    yy = []
    if (len(sys.argv) != 2):
        printf("Must specifiy a map arg")
        return 0
    file_name = sys.argv[1]
    print("Using map {0}".format(sys.argv[1]))
    with open(file_name) as file:
        for line in file:
            if match := pattern_between.match(line):
                print(f"Between {match.group(1)} {match.group(2)} {match.group(3)}")
                nodes.append(Node(type = NodeType.BETWEEN, name = match.group(1), name_first = match.group(2), name_second = match.group(3)))
            elif match := pattern_from.match(line):
                print(f"from {match.group(1)} {match.group(2)} {match.group(3)} {match.group(4)}")
                nodes.append(Node(type = NodeType.FROM, name = match.group(1), x = int(match.group(2)), y = int(match.group(3)), name_first = match.group(4)))
            elif match := pattern_at.match(line):
                print(f"at {match.group(1)} {match.group(2)} {match.group(3)}") 
                nodes.append(Node(type = NodeType.AT, name = match.group(1), x = int(match.group(2)), y = int(match.group(3))))           
            else: 
                raise ValueError(f"Failed to match line = '{line}'")

    print("nodes")
    #for node in nodes:
    #    print(nodes)

    print("Build Binary Tree for shovel")

    solution_tree = []

    for node in nodes:
        if (node.name == "SHOVEL"):
            solution_tree.append(node)
        if node.type == NodeType.AT:
           xx.append(node.x)
           yy.append(node.y)


    #print(solution_tree)

    last_len = 0
    n = find_node("GWSP",nodes)
    print("GWSP {0}".format(n))
    while len(solution_tree) != last_len:
        last_len = len(solution_tree)

        #add nodes to from's and betweens.  until no nodes can be added
        for node in solution_tree:
            if node.type == NodeType.BETWEEN:
                if node.first == None:
                    node.first = find_node(node.name_first, nodes)
                    solution_tree.append(node.first)
                if node.second == None: 
                    node.second = find_node(node.name_second, nodes)
                    solution_tree.append(node.second)
                if node.first == None or node.second == None:
                    raise ValueError(f"Malformed between node {node}")
            elif node.type == NodeType.FROM:
                if node.first == None:
                    node.first = find_node(node.name_first, nodes)
                    solution_tree.append(node.first)
                if node.first == None or node.second != None:
                    raise ValueError(f"Malformed at node {node}")

    print("Solution tree")
    for n in solution_tree:
        print(f"{n.name}")
    print("Turn all froms and betweens into at's until there are not froms and betweens")


    foundNonAts = True
    count = 0
    while foundNonAts:
        count +=1
        print (count)
        foundNonAts = False
        for n in solution_tree:
            if n.type == NodeType.BETWEEN:
                if n.first.type == NodeType.AT and n.second.type == NodeType.AT:
                    #We can change this to an AT
                    n.type = NodeType.AT
                    n.x = (n.first.x + n.second.x)//2
                    n.y = (n.first.y + n.second.y)//2
                #    xx.append(n.x)
                #    yy.append(n.y)
                    n.name_first = n.name_second = ''
                    n.first = n.second = None
                    if n.name == 'NBG':
                        print(f"X {n.x} {n.y}")
                foundNonAts = True
            if n.type == NodeType.FROM:
                if n.first.type == NodeType.AT:
                    n.type = NodeType.AT
                    n.x += n.first.x
                    n.y += n.first.y
                #    xx.append(n.x)
                #    yy.append(n.y)
                    n.name_first = n.name_second = ''
                    n.first = n.second = None
                foundNonAts = True
            #if n.type == NodeType.AT:
            #    xx.append(n.x)
            #    yy.append(n.y)

    print(solution_tree[0])
    print(f"{len(xx)} {len(yy)}")
#    plt.scatter(xx, yy) 
#    plt.grid(True)
#    plt.axis("equal")
#    plt.show()
if __name__ == "__main__":
    main()