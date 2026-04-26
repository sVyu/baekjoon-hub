import sys
input = sys.stdin.readline

a, b = map(int, input().split())
a_set = set(map(int, input().split()))
b_set = set(map(int, input().split()))
print(len(a_set) + len(b_set) - 2*len(a_set.intersection(b_set)))