import sys
input = sys.stdin.readline

def solve():
    num = int(input())
    num_list = [list(map(int, input().split())) for _ in range(num)]
    # print(*num_list)

    for i in sorted(num_list, key=lambda x:(x[1], x[0])):
        print(i[0], i[1])

solve()