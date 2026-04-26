import sys
input = sys.stdin.readline

def solve():
    N, S = map(int, input().split())
    nums = list(map(int, input().split()))
    # input()
    print(input().rstrip()[::-1])

solve()