import sys
input = sys.stdin.readline
from collections import defaultdict
sys.setrecursionlimit(int(1e5))

def dfs(g, v):
    # print("v", v)
    # 가장 큰 값, 두 번째로 큰 값, 현재까지 체크한 트리의 지름 
    first_max, second_max, ans = 0, 0, 0

    for next_v, cost in g[v]:
        next_cost, this_ans = dfs(g, next_v)
        ans = max(ans, this_ans)

        this_cost = next_cost + cost
        if first_max <= this_cost:
            second_max = first_max
            first_max = this_cost

        elif second_max < this_cost:
            second_max = this_cost

    # print(v, first_max, second_max, ans)
    return [first_max, max((first_max + second_max), ans)]

def solve():
    n = int(input())
    g = defaultdict(list)
    for _ in range(n-1):
        a, b, c = map(int, input().split())
        g[a].append([b, c])

    # print("dfs start =====")
    # 정점은 1부터
    print(dfs(g, 1)[1])

solve()