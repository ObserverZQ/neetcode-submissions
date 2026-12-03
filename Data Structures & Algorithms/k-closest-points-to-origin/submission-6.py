class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # get a tuple list, first element is dist to origin
        # a min heap of size k, output all elements in it.
        heap = []
        for x, y in points:
            dist = x ** 2 + y ** 2
            heapq.heappush(heap, (-dist, x, y))
            if len(heap) > k:
                heapq.heappop(heap)
        return [[x, y] for _, x, y in heap]