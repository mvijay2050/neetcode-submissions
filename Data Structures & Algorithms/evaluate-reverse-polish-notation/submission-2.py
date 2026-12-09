class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        nums = []

        for token in tokens:
            if token == '+':
                b = int(nums.pop())
                a = int(nums.pop())
                res = a+b
                nums.append(res)
            elif token == '-':
                b = int(nums.pop())
                a = int(nums.pop())
                res = a-b
                nums.append(res)
            elif token == '*':
                b = int(nums.pop())
                a = int(nums.pop())
                res = a*b
                nums.append(res)
            elif token == '/':
                b = int(nums.pop())
                a = int(nums.pop())
                res = int(a/b)
                nums.append(res)
            else:
                nums.append(int(token))


        return nums[-1]