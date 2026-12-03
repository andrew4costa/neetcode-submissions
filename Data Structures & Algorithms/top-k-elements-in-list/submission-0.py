from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        have an array
        we need to count frequency of each element in the array
        sort array? not really.
        store in dict as key,val pair (shift by one)
        """
        count = {}
        for n in nums:
            count[n] = 1+count.get(n, 0)
        
        arr = []
        for num, cnt in count.items():
            arr.append([cnt,num])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        
        return res