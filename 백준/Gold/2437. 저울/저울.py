import sys
input = sys.stdin.readline
n = int(input())
weight_list = sorted(list(map(int, input().split())))
# print(weight_list)

def solve():
    if(weight_list[0] != 1): return 1
    else:
        max_limit = 1
        for i in range(1, n):
            if(weight_list[i] > max_limit + 1): return max_limit+1
            else: # weight_list[i] <= max_limit +1
                max_limit += weight_list[i]
        # 제일 무거운 추까지 연속적으로 무게를 잴 수 있는 경우
        return max_limit+1

print(solve())