class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        answer = []
        subset = []
        candidates.sort()

        def helper(start, remain):
            if remain == 0:
                answer.append(subset[:])
                return
            
            for i in range(start, len(candidates)):
                if candidates[i] > remain:
                    return

                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                subset.append(candidates[i])
                helper(i + 1, remain - candidates[i])
                subset.pop()
        
        helper(0, target)

        return answer

        