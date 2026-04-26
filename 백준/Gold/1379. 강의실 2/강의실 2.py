import sys
from queue import PriorityQueue
input = sys.stdin.readline

N = int(input())
course_list = [list(map(int, input().split())) for _ in range(N)]
course_list = sorted(course_list, key=lambda x:(x[1], x[2]))
course_room_dict = dict()

pque = PriorityQueue()
pque.put((0, 1))
ans = 1
for idx in range(N):
    min_val, room_num  = list(pque.get())
    if course_list[idx][1] < min_val:
        ans += 1
        pque.put((min_val, room_num))
        room_num = ans

    course_room_dict[course_list[idx][0]] = room_num
    pque.put((course_list[idx][2], room_num))

print(ans)
for x in range(1, N+1):
    print(course_room_dict[x])