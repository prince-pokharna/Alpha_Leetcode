class Solution:
    def longestWord(self, words: list[str]) -> str:
        words.sort()

        valid = {""}
        result = ""

        for word in words :
            if word[:-1] in valid:
                valid.add(word)

            if len(word) > len(result):
                result = word

        return result
