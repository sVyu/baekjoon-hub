import sys
import itertools

input = sys.stdin.readline

n, m = map(int, input().split())
num_list = sorted(list(map(int, input().split())))
ans_list = dict()

for i in itertools.combinations_with_replacement(num_list, m):
    if i not in ans_list:
        print(*i)
        ans_list[i] = 1