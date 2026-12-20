class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        answer = []
        parentheses = [0] * n * 2

        def helper(left, right, index):
            if right < left:
                return
            
            if right == 0 and left == 0:
                answer.append("".join(parentheses))
                return
            
            if left > 0:
                parentheses[index] = '('
                helper(left - 1, right, index + 1)
            
            if right > 0:
                parentheses[index] = ')'
                helper(left, right - 1, index + 1)
        
        helper(n, n, 0)

        return answer
