import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # min heap. the top is the smallest, so for a heap of size k, the top element is the kth largest, after we have pushed all elements and removing the top when the size surpasses k
        # time: O(nlogk)
        heap = []
        for n in nums:
            heapq.heappush(heap, n)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]