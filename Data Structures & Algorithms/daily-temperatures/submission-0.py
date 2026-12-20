class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [-1] * len(temperatures)
        # [temperature, index]
        stack = deque()

        for i in range(len(temperatures)):
            while len(stack) != 0 and temperatures[i] > stack[-1][0]:
                temperature = stack.pop()
                answer[temperature[1]] = i - temperature[1]
            
            stack.append([temperatures[i], i])
        
        for temperature in stack:
            answer[temperature[1]] = 0
        
        return answer
            