class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        

        name = strs[0]
        
        for index, ch  in enumerate(name):
            
            for i in range(1, len(strs)):

                if index == len(strs[i]) or strs[i][index] != ch:
                    return name[:index]


        return name