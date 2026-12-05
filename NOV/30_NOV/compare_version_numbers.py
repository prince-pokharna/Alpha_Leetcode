class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        ver1 = version1.split(".")
        ver2 = version2.split(".")

        num1 = 0
        num2 = 0

        i = 0
        while i < max(len(ver1) , len(ver2)):
            num1 = int(ver1[i]) if i < len(ver1) else 0
            num2 = int(ver2[i]) if i < len(ver2) else 0

            if num1 > num2 :
                return 1
            if num2 > num1 :
                return -1

            i += 1

        return 0