import sys
input = sys.stdin.readline
from collections import defaultdict

def solve():
    N = int(input())
    nums = list(map(int, input().split()))
    d = defaultdict(int)
    for n in nums:
        d[n] += 1

    ans = [-1]*N
    stack = []
    for idx in range(N):
        while stack and d[nums[stack[-1]]] < d[nums[idx]]:
            ans[stack.pop()] = nums[idx]
        stack.append(idx)

    print(*ans)

solve()