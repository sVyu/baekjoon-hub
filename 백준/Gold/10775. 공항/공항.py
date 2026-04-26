import sys
input = sys.stdin.readline

G = int(input())
parent = [i for i in range(G+1)]

def find_parent(x):
    if x != parent[x]:
        parent[x] = find_parent(parent[x])
    return parent[x]

ans = 0
for _ in range(int(input())):
    gi = int(input())

    # if parent[gi] == 0:
    if find_parent(gi) == 0:
        break

    ans += 1
    # parent[find_parent(parent[gi])] -= 1
    parent[parent[gi]] -= 1
    find_parent(gi)
    # print(ans, parent)

print(ans)