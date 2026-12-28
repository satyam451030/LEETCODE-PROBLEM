from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        idx = 0
        times = 0
        q = deque(students)
        while q and times < len(q):
            if q[0] == sandwiches[idx]:
                q.popleft()
                idx += 1
                times = 0
            else:
                q.append(q.popleft())
                times += 1
        return times

        
