import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq_map = {}
        max_freq = 0
        num_max_freq = 0
        for task in tasks:
            if task not in freq_map:
                freq_map[task] = 1
            else: 
                freq_map[task] += 1
                max_freq = max(freq_map[task], max_freq)

        heap = [(-freq, task) for task, freq in freq_map.items()]
        heapq.heapify(heap)
        while heap:
            freq, task = heapq.heappop(heap) 
            if -freq == max_freq:
                num_max_freq += 1
            else:
                break
        return max(len(tasks), (max_freq - 1) * (n+1) + num_max_freq)

        # a -> b -> c -> idle -> a -> idle -> idle -> idle -> A
        # if num tasks < n:
            # There will be idle and out is just max_freq_task * occurances
            # max_freq + max_freq(n) - n
        # if num tasks >= n:
            # Get max freq,  
        
        