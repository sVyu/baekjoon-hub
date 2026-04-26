import sys
from collections import defaultdict
input = sys.stdin.readline

def dfs(tree, num, target):
    global ans
    if num in tree and num != target:
        for n in tree[num]:
            if n != target:
                dfs(tree, n, target)
            else:
                if len(tree[num]) == 1:
                    ans += 1
    else:
        if num != target:
            ans += 1

def solve():
    N = int(input())
    n_list = list(map(int, input().split()))
    target = int(input())
    tree = defaultdict(list)
    root_node_num = -1

    for idx in range(N):
        if n_list[idx] != -1:
            tree[n_list[idx]].append(idx)
        else:
            root_node_num = idx

    # print(tree)
    # if target in tree:
    #     tree.pop(target)
    # print(tree)

    global ans
    ans = 0

    dfs(tree, root_node_num, target)
    print(ans)

solve()
