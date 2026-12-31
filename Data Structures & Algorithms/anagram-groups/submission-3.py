class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        mp_frequencies = {}
        for word in strs:
            freq = [0] * 26
            for char in word:
                freq[ord(char) - ord('a')] += 1
            key = tuple(freq)
            if key in mp_frequencies:
                mp_frequencies[key].append(word)
            else:
                mp_frequencies[key] = [word]
        for keyvalue in mp_frequencies.values():
            result.append(keyvalue)
        return result
            
        