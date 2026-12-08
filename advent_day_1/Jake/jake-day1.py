# Advent of Code - Day 1
# Jake Marugg, December 2026

# I didn't get a Christmas tree this year so this is the next closest thing

from math import prod

# Helper function to process input
def ingest_input(file: str) -> list:
    
    input = []
    
    with open(file, "r") as _ids:
        for line in _ids:
            input.append(int(line)) 
            
    return input

# Tree node, our decorations
class Node:
    def __init__(self, value):
        self.value = value
        self.count = 1
        self.left: "Node | None" = None
        self.right: "Node | None" = None

# Frequency tree, stores values but increments occurences instead of allowing duplicates
# Like a Chirstmas tree, but much more exciting
class Tree:
    def __init__(self) -> None:
        self.root = None
    
    def insert(self, value) -> None:
        if self.root is None:
            self.root = Node(value)
            return
        current = self.root
        
        while True:
            if value == current.value:
                current.count +=1
                return
                
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
                
            else:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right
        
    def n_frequent(self, n: int, reverse: bool = True) -> list[tuple[int, int]]:
        frequencies: list[tuple[int, int]] = []
        
        def traverse(node: Node | None) -> None:
            if node is None:
                return
            
            traverse(node.left)
            frequencies.append((node.value, node.count))
            traverse(node.right)

        traverse(self.root)
        
        frequencies.sort(key=lambda item: item[1], reverse=reverse)

        return frequencies[:n]


def main():
    
    # Part 1

    tree = Tree()
    
    for gift in ingest_input(file="input.txt"): 
        tree.insert(gift)
    
    print(f"Top three:      {prod(value for value, _ in tree.n_frequent(3))}")
    
    # Part 2
    
    print(f"Bottom three:   {prod(value for value, _ in tree.n_frequent(3, False))}")
    
    return 0
    
        
if __name__ == "__main__":
    main()