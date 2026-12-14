class Node():
    def __init__(self, char):
        self.char = char
        self.children = defaultdict(str) 

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # build trie with words
        root = Node('/')
        cur = root
        r_len, c_len = len(board), len(board[0])
        visited = set()
        out = set() 

        for word in words:
            for char in word:
                if char not in cur.children:
                    cur.children[char] = Node(char)
                cur = cur.children[char]
            cur.children['*'] = Node('*')
            cur = root

        def dfs(i, j, cur, path):
            nonlocal out
            if '*' in cur.children and path not in out:
                out.add(path)
            if ((i, j) in visited) or i < 0 or j < 0 or i >= r_len or j >= c_len:
                return 
            
            visited.add((i, j))
            if board[i][j] in cur.children:
                dfs(i+1, j, cur.children[board[i][j]], path + board[i][j])
                dfs(i-1, j, cur.children[board[i][j]], path + board[i][j])
                dfs(i, j+1, cur.children[board[i][j]], path + board[i][j])
                dfs(i, j-1, cur.children[board[i][j]], path + board[i][j])
            visited.remove((i,j))
            

        # visit every node and see if in root children
        for row in range(len(board)):
            for col in range(len(board[0])):
                dfs(row, col, root, '')

        return list(out)
