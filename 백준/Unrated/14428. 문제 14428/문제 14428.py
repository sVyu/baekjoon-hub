import sys
input = sys.stdin.readline

INF = int(1e9)+1

def init(s, e, nd, nums, tree):
    if s == e:
        tree[nd] = [nums[s], s]
        return tree[nd]

    mid = (s+e)//2
    lnd, rnd = init(s, mid, nd*2, nums, tree), init(mid+1, e, nd*2+1, nums, tree)
    tree[nd] = lnd if lnd[0] <= rnd[0] else rnd
    return tree[nd]

def show(s, e, nd, l, r, tree):
    if (e < l) or (r < s): return [INF, INF];
    elif (l <= s) and (e <= r): return tree[nd];

    mid = (s+e)//2
    lnd, rnd = show(s, mid, nd*2, l, r, tree), show(mid+1, e, nd*2+1, l, r, tree)
    # 놓친 부분, show라서 값을 노드에 값을 대입 하는 부분이 있으면 안 됨
    # tree[nd] = (lnd if lnd[0] <= rnd[0] else rnd) 
    return lnd if lnd[0] <= rnd[0] else rnd

def update(s, e, nd, idx, val, tree):
    # if not (s <= idx <= e): return [INF, INF];
    if not (s <= idx <= e):
        # print("haha", s, e, idx, tree[nd])
        return tree[nd];

    if s == e == idx:
        # print("im idx?", s, e, idx)
        tree[nd] = [val, idx];
        return tree[nd];

    mid = (s+e)//2
    lnd, rnd = update(s, mid, nd*2, idx, val, tree), update(mid+1, e, nd*2+1, idx, val, tree)
    tree[nd] = (lnd if lnd[0] <= rnd[0] else rnd)
    return tree[nd]

def cal_tree_len(N):
    tl = 1
    while tl < N:
        tl *= 2
    tl *= 2
    return tl

def solve():
    N = int(input())
    nums = list(map(int, input().split()))
    M = int(input())
    # value, value's_index
    tree = [[INF, INF] for _ in range(cal_tree_len(N))]
    init(0, N-1, 1, nums, tree)
    # print(tree)

    for _ in range(M):
        a, b, c = map(int, input().split())
        if a == 1:
            update(0, N-1, 1, b-1, c, tree)
        else:
            print(show(0, N-1, 1, b-1, c-1, tree)[1]+1)
        # print(tree)

solve()