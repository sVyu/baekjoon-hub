import sys
input = sys.stdin.readline

def solve():
    max_index = -1
    max_sum = 0
    for i in range(5):
        list_sum = sum(list(map(int, input().split())))
        if(max_sum < list_sum):
            max_index = i
            max_sum = list_sum
    return max_index+1, max_sum

print(*solve())