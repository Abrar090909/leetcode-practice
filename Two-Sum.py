1class Solution:
2    def twoSum(self, nums: List[int], target: int) -> List[int]:
3
4        hash_set = {}
5
6        for i in range(len(nums)):
7
8            remains = target - nums[i]
9
10            num = nums[i]
11
12            if remains in hash_set:
13
14                return [hash_set[remains],i]
15            
16            hash_set[num] = i
17
18            
19            
20
21
22
23        
24        
25            
26        