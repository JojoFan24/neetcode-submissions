class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count_map = {}

        for num in nums:
            if num not in count_map:
                count_map[num] = 1
            else:
                count_map[num] += 1
        
        max_key = max(count_map, key=count_map.get)

        return max_key

