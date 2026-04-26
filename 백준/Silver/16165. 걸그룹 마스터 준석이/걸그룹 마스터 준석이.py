import sys
input = sys.stdin.readline

N, M = map(int, input().split())
girlGroupDict1 = dict()
girlGroupDict2 = dict()

for _ in range(N):
    groupName = input().rstrip()
    cnt = int(input())
    members = sorted([input().rstrip() for _ in range(cnt)])
    girlGroupDict1[groupName] = members
    
    for m in members:
        girlGroupDict2[m] = groupName

for _ in range(M):
    name = input().rstrip()
    n = int(input())
    if n == 0:
        print(*girlGroupDict1[name], sep='\n')
    else:
        print(girlGroupDict2[name])