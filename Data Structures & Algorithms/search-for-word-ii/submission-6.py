class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.word = True

class Solution:
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.add(word)
        
        ROWS, COLS = len(board), len(board[0])
        ans = set()
        visit = set()
        root = trie.root

        def dfs(r, c, node, word):
            if r not in range(ROWS) or c not in range(COLS):
                return
            
            if board[r][c] not in node.children:
                return
            
            if (r, c) in visit:
                return
            
            visit.add((r, c))
            word += board[r][c]
            node = node.children[board[r][c]]
            if node.word:
                ans.add(word)
            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)
            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
        
        return list(ans)
        