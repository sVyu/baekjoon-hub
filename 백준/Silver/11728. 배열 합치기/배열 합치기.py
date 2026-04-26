import sys
input = sys.stdin.readline

input()
list_A = list(map(int, input().split()))
list_B = list(map(int, input().split()))
list_A += list_B

print(*sorted(list_A))