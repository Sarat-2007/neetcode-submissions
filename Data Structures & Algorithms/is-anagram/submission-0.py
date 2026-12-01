class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        self_s = {}
        self_t = {}

        if len(s) != len(t):
            return False

        if sorted(s) == sorted(t):
            return True
        else:
            return False
    if isAnagram == False:
        print("false")
    else:
        print("true")
        