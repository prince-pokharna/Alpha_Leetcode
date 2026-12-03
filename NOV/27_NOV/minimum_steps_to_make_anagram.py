class Solution:
    def minSteps(self, s: str, t: str) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch,0) + 1

        for ch in t:
            freq[ch] = freq.get(ch,0) - 1

        steps = 0

        for value in freq.values():
            steps += abs(value)

        return steps

        