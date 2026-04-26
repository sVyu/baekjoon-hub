import sys
from queue import PriorityQueue

n_card_num = int(input())
card_num_list = [int(sys.stdin.readline()) for _ in range(n_card_num)]
total_count = 0

que = PriorityQueue()   # size default : infinite

for i in range(n_card_num):
    que.put(card_num_list[i])

# for _ in range(n_card_num):
#     print(que.get())

for _ in range(n_card_num - 1):
    new_card_num = que.get() + que.get()
    total_count += new_card_num
    que.put(new_card_num)

print(total_count)