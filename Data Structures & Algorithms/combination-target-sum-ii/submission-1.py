class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        answer = []
        subset = []
        candidates.sort()

        def helper(index, remain):
            if remain == 0:
                answer.append(subset[:])
                return
            
            if index >= len(candidates) or remain < 0:
                return
            
            subset.append(candidates[index])
            helper(index + 1, remain - candidates[index])
            subset.pop()

            while index + 1 < len(candidates) and candidates[index] == candidates[index + 1]:
                index += 1
            
            helper(index + 1, remain)
        
        helper(0, target)

        return answer
