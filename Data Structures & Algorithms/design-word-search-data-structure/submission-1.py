class TrieNode:
    def __init__(self):
        self.char = {}
        self.end = False
    

class WordDictionary:

    def __init__(self):
        self.root= TrieNode() 

    def addWord(self, word: str) -> None:

        curr = self.root
        
        length = 0
        for c in range(len(word)):
            if word[c] not in curr.char:
                curr.char[word[c]] = TrieNode()

            curr = curr.char[word[c]]
                 
        curr.end = True

    def search(self, word: str) -> bool:
        def dfs(j, root):
            curr = root
            
            for c in range(j, len(word)):
                if word[c] == '.':
                    for child in curr.char.values():
                        if dfs(c + 1, child):
                            return True
                    return False
                else:
                    if word[c] not in curr.char:
                        return False
                    curr = curr.char[word[c]]

            return curr.end

        return dfs(0, self.root)            

            
                
        
        
