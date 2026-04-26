import sys
input = sys.stdin.readline

def solve():
    names = set()
    for _ in range(int(input())):
        name, move = input().rstrip().split()
        names.add(name) if move == 'enter' else names.remove(name)
    print(*sorted(names, reverse=True), sep='\n')

solve()