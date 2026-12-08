
import heapq

class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:

        available = list(range(n))
        heapq.heapify(available)

        occupied = []

        count = [0] * n

        meetings.sort()

        for start, end in meetings:

            while occupied and occupied[0][0] <= start:
                end_time, room = heapq.heappop(occupied)
                heapq.heappush(available, room)

            if available:
                room = heapq.heappop(available)
                new_end = end

            else:
                end_time, room = heapq.heappop(occupied)
                new_end = end_time + (end - start)

            count[room] += 1

            heapq.heappush(occupied, (new_end, room))

        return count.index(max(count))
