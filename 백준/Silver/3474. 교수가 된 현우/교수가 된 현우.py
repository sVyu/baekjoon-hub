import sys
input = sys.stdin.readline

for _ in range(int(input())):
    T = int(input())
    ans, div_num = 0, 5

    while div_num <= T:
        ans += T // div_num
        div_num *= 5
    print(ans)