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
                    for new_node in node.children.values():
                        if dfs(new_node, i+1):
                            return True
                    return False
                elif word[i] in node.children:
                    node = node.children[word[i]]
                else:
                    return False
            return node.isWord

        return dfs(curr_node, 0)

            
        
