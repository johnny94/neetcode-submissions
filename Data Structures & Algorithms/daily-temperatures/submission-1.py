class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        # [temperature, index]
        stack = deque()

        for i in range(len(temperatures)):
            while len(stack) != 0 and temperatures[i] > stack[-1][0]:
                temperature = stack.pop()
                answer[temperature[1]] = i - temperature[1]
            
            stack.append([temperatures[i], i])
        
        return answer
            