import sys
input = sys.stdin.readline

for _ in range(int(input())):
    str_list = list(input().rstrip())
    print(str_list[0], str_list[-1], sep='')