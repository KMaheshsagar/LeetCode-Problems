class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        f = [0]*26
        l = 0
        ans = 0
        for r in range(len(s)):
            f[ord(s[r]) - 65] += 1
            while (r-l+1) - max(f) > k:
                f[ord(s[l]) - 65] -= 1
                l += 1
            ans = max(ans, r-l+1)
        return ans