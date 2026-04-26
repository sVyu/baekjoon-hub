import sys
input = sys.stdin.readline

for _ in range(int(input())):
    if 6 <= len(list(map(str, input().rstrip()))) <= 9:
        print("yes")
    else:
        print("no")