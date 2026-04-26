import sys
input = sys.stdin.readline

val_sum = int(input())
for _ in range(int(input())):
    a, b = map(int, input().split())
    val_sum -= a*b

if val_sum == 0:
    print("Yes")
else:
    print("No")