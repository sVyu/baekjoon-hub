import sys
import math
input = sys.stdin.readline

for _ in range(int(input())):
    num_list = list(map(int, input().split()))
    print(math.factorial(num_list[1])//(math.factorial(num_list[0]) * math.factorial(num_list[1]-num_list[0])))