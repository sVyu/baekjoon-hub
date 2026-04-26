import sys
lines = sys.stdin.readlines()
for line in lines:
    print(sum(list(map(int, line.rsplit()))))