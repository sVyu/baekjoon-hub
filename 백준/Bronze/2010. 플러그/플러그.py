import sys
input = sys.stdin.readline

num = int(input())
sum = -(num-1)
for _ in range(num):
    sum += int(input())
print(sum)
