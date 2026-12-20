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
    
    def _find_node(self, x: Node, prefix: str, d: int) -> Optional[Node]:
        def helper(x, d):
            if x == None: return None
            if d == len(prefix): return x
            c = prefix[d]

            return helper(x.next_node.get(c), d + 1)

        return helper(self.root, d)

    def search(self, word: str) -> bool:
        node = self._find_node(self.root, word, 0)

        return False if not node else node.val

    def startsWith(self, prefix: str) -> bool:
        return self._find_node(self.root, prefix, 0) is not None
        