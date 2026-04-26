import sys
input = sys.stdin.readline

N, A = input().split()
N = int(N)
d = dict({'Y':1, 'F':2, 'O':3})
name = set([input() for _ in range(N)])
print(len(name)//d[A])