class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }

        answer = []
        def helper(cur, index):
            if index == len(digits):
                if len(cur) != 0:
                    answer.append("".join(cur))
                return
            
            for letter in letters[digits[index]]:
                cur.append(letter)
                helper(cur, index + 1)
                cur.pop()

        helper([], 0)
        
        return answer