class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
class WordDictionary:

    def __init__(self):
        self.node = TrieNode()

    def addWord(self, word: str) -> None:
        curr_node = self.node
        for ch in word:
            if ch not in curr_node.children:
                curr_node.children[ch] = TrieNode()
            curr_node = curr_node.children[ch]
        curr_node.isWord = True
        return

    def search(self, word: str) -> bool:

        curr_node = self.node

    
        def dfs(node, index):
            
            for i in range(index, len(word)):
                if word[i]==".":
                    for child in node.children.values():
                        if dfs(child, i+1):
                            return True
                    return False
                else:
                    if word[i] not in node.children:
                        return False
                    node = node.children[word[i]]
            return node.isWord

        return dfs(curr_node, 0)

            
        
