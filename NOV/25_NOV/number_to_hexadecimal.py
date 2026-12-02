class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        hex_seq = "0123456789abcdef"
        res = ""

        num = num & 0xffffffff

        while num > 0 :
            remainder = num & 15
            res = hex_seq[remainder] + res
            num = num >> 4

        return res

