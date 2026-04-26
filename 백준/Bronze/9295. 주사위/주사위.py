import sys
input = sys.stdin.readline

for i in range(1, int(input())+1):
    print("Case {0}: {1}".format(i, sum(map(int, input().split()))))