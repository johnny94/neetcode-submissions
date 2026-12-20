class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        
        cur.is_end = True

    def _find_node(self, prefix) -> Optional[TrieNode]:
        cur = self.root
        for c in prefix:
            if c not in cur.children:
                return None
            cur = cur.children[c]
        
        return cur

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return False if not node else node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None
        