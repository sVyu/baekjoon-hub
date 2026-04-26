import sys
input = sys.stdin.readline

N = int(input())
print(*sorted([int(input()) for _ in range(N)], reverse=True), sep='\n')