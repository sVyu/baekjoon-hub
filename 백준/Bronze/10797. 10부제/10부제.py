import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    n_list = list(map(int, input().split()))
    sum = 0

    for i in n_list:
        if i == n:
            sum += 1
    print(sum)

solve()