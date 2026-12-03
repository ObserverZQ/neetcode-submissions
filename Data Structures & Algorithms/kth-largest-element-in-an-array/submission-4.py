class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # nlargest() returns a list of k largest elements
        return heapq.nlargest(k, nums)[-1]