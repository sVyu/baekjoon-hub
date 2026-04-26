from queue import PriorityQueue
import sys
input = sys.stdin.readline

def solve():
    que = PriorityQueue()

    for i in range(int(input())):
        num = int(input())
        if num == 0:
            if que.qsize() == 0: print(0)
            else: print(-que.get())
        else: que.put(-num)

solve()