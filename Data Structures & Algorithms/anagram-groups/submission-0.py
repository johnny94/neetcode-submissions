class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = []
        counter = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            
            key = tuple(count)
            if key in counter:
                counter[key].append(s)
            else:
                counter[key] = [s]
        
        for k in counter:
            answer.append(counter[k])
        
        return answer
            