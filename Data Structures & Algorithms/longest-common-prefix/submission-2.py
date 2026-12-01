class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        common = {}
        lent = []
        for i in range(len(strs)):
            lent.append(len(strs[i]))
        ans = ''
        for j in range(min(lent)):
            for i in range(len(strs)):
                if strs[i][j] != strs[0][j]:
                    return ans
            ans += strs[0][j]
        return ans