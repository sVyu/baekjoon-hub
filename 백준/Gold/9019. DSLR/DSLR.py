import sys
input = sys.stdin.readline
from collections import deque

def check_visited(que, visited, next_num, tmp_cmd, ans_dict):
    if not visited[next_num]:
        visited[next_num] = True
        que.append([next_num, tmp_cmd])
        ans_dict[next_num] = tmp_cmd

def bfs(que, visited, ans_dict):
    n, cmd = que.popleft()

    # D
    next_num = (n*2)%10000
    check_visited(que, visited, next_num, cmd + "D", ans_dict)

    # S
    next_num = (n-1)%10000
    check_visited(que, visited, next_num, cmd + "S", ans_dict)

    # L
    next_num = (n * 10) % 10000 + (n * 10) // 10000
    check_visited(que, visited, next_num, cmd + "L", ans_dict)

    # R
    next_num = (n // 10) + (n % 10)*1000
    check_visited(que, visited, next_num, cmd + "R", ans_dict)

def solve():
    for _ in range(int(input())):
        A, B = map(int, input().split())

        que = deque()
        # que.append([A, "[]"])
        que.append([A, ""])
        visited = [False] * int(1e4)
        visited[A] = True
        ans_dict = dict()

        while que:
            if B in ans_dict:
                print(ans_dict[B])
                break

            bfs(que, visited, ans_dict)

solve()