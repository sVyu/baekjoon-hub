import sys
input = sys.stdin.readline

for _ in range(int(input())):
    input()
    x_list = sorted(list(map(int, input().split())))
    print(2*(x_list[-1]-x_list[0]))