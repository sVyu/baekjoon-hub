import sys
input = sys.stdin.readline

for _ in range(int(input())):
    ns = list(map(int, input().split()))
    avg = sum(ns[1:])/ns[0]
    print('{:.3f}%'.format(100*sum(1 for n in ns[1:] if n > avg)/ns[0]))