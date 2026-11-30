class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_map = {}

        # Prepare map of frequency of each element O(n) then sort by values and return first k elements
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1

        

        sorted_keys = sorted(freq_map, key=freq_map.get, reverse=True)

        return sorted_keys[:k]