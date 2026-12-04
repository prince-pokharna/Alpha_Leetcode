class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split()

        for ch in range(len(words)) :
            if words[ch].startswith(searchWord):
                return ch+1

        return  -1