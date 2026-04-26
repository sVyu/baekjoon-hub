import sys
input = sys.stdin.readline

for _ in range(int(input())):
    n, input_str = map(str, input().split())
    n, input_str = int(n), list(input_str)

    input_str.pop(n-1)
    print(*input_str, sep='')