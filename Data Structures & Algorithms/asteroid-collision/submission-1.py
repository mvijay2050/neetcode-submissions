class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        res = []

        
        for ast in asteroids:

            while res and res[-1] > 0 and ast <0:
                if abs(ast) > res[-1]:
                    res.pop()
                elif abs(ast) == res[-1]:
                    res.pop()
                    break
                else:
                    break
            else:
                res.append(ast)

        return res

        