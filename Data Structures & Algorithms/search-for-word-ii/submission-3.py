class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = True
    
    def remove(self, word):
        curr = self.root
        for c in word:
            if c in curr.children:
                curr = curr.children[c]

class Solution:
    def dfs(self, curr_sol, max_len):
        if len(curr_sol) > max_len:
            return False
        


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        trie = Trie()
        root = trie.root

        for word in words:
            trie.insert(word)

        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if (r not in range(ROWS) or
                c not in range(COLS) or
                (r, c) in visit or
                board[r][c] not in node.children):
                return
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.word:
                res.add(word)
                trie.remove(word)
            
            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)
            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
        
        return list(res)
                        