from queue import PriorityQueue
import sys
input = sys.stdin.readline

def rooms_count(num, class_list):
    que = PriorityQueue()
    count = 0

    for i in range(num):
        # class가 없거나, 제일 빨리 끝나는 class보다 시작이 빠른 경우
        if(que.empty() or que.queue[0] > class_list[i][0]) :
            count += 1
        else:
            que.get()

        que.put(class_list[i][1])
        # print("(1)", que.queue)
        # print("(2)", que.queue[0])
    return count


num = int(input())
class_list = sorted([list(map(int, input().split())) for _ in range(num)], key=lambda x:(x[0], x[1]))
# print(class_list)
print(rooms_count(num, class_list))