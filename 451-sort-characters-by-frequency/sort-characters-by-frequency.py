class Solution:
    def frequencySort(self, s: str) -> str:
        # 1. Count frequencies manually
        freq = {}
        for i in s:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
                
        sorted_keys = sorted(freq.keys(), key=lambda x: freq[x], reverse=True)
        
        t = ""
        for i in sorted_keys:
            t += i * freq[i]
            
        return t
