
class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0

        for right in range(2, len(s)):
            window = s[right-2:right+1]

            if len(set(window)) == 3:
                count += 1

        return count
