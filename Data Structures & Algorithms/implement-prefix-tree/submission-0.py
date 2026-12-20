class Node:
    def __init__(self):
        self.val = False
        self.next_node = {}

class PrefixTree:
    def __init__(self):
        self.root = None

    def insert(self, word: str) -> None:
        def helper(x: Node, d: int):
            if not x: x = Node()
            if d == len(word):
                x.val = True
                return x
            
            c = word[d]
            x.next_node[c] = helper(x.next_node.get(c), d + 1)
            return x

        self.root = helper(self.root, 0)

    def search(self, word: str) -> bool:
        def helper(x, d):
            if x == None: return False
            if d == len(word): return x.val
            c = word[d]

            return helper(x.next_node.get(c), d + 1)

        return helper(self.root, 0)

    def startsWith(self, prefix: str) -> bool:
        def helper(x, d):
            if x == None: return False
            if d == len(prefix): return True
            c = prefix[d]

            return helper(x.next_node.get(c), d + 1)

        return helper(self.root, 0)
        