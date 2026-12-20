class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        for num in nums:
            counter[num] += 1
        
        for num, count in counter.items():
            freq[count].append(num)
        
        answer = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                answer.append(num)
                if len(answer) == k:
                    return answer
        
        return answer
        