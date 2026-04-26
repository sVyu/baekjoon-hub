import sys
input = sys.stdin.readline

for _ in range(int(input())):
    c, v = map(int, input().split())
    print("You get {0} piece(s) and your dad gets {1} piece(s).".format(c//v, c%v))