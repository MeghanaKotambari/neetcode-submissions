
import heapq

class Solution:
    def minInterval(self, intervals, queries):
        intervals.sort()
        
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))
        
        result = [-1] * len(queries)
        heap = []
        
        i = 0
        n = len(intervals)
        
        for q, idx in sorted_queries:
            
            while i < n and intervals[i][0] <= q:
                left, right = intervals[i]
                length = right - left + 1
                
                heapq.heappush(heap, (length, right))
                i += 1
            
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            
            if heap:
                result[idx] = heap[0][0]
        
        return result
