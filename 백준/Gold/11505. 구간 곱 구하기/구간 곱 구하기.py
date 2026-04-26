import sys
input = sys.stdin.readline
mod = int(1e9)+7

def init(s, e, node, nums, tree):
    if s == e:
        tree[node] = nums[s]
        return tree[node]

    mid = (s+e)//2
    tree[node] = (init(s, mid, node*2, nums, tree)*init(mid+1, e, node*2+1, nums, tree))%mod
    return tree[node] # 놓친 부분

def show(s, e, node, left, right, tree):
    if (e < left) or (right < s): return 1;
    elif (left <= s) and (e <= right): return tree[node];
    # print("[show] s, e", s, e)

    mid = (s+e)//2
    return (show(s, mid, node*2, left, right, tree)*(show(mid+1, e, node*2+1, left, right, tree)))%mod

def update(s, e, node, index, diff, tree):
    # 타겟 index를 벗어나는 범위의 node면 return[node];
    if not (s <= index <= e):
        # return; # 놓친 부분
        return tree[node]; # return 1; 도 아님

    # 최하단 자식 노드
    if s == e:
        # 타겟이면 수정
        if s == index:
            tree[node] = diff
        return tree[node]

    mid = (s+e)//2
    tree[node] = (update(s, mid, node*2, index, diff, tree)*update(mid+1, e, node*2+1, index, diff, tree))%mod
    return tree[node]

def cal_tree_len(N):
    tree_len = 1
    while tree_len < N:
        tree_len *= 2
    tree_len *= 2 # 놓친 부분
    return tree_len

def solve():
    N, M, K = map(int, input().split())
    nums = [int(input()) for _ in range(N)]
    tree = [1]*(cal_tree_len(N))
    init(0, N-1, 1, nums, tree)
    # print(tree)

    # 구간 곱 출력
    for _ in range(M+K):
        a, b, c = map(int, input().split())
        if a == 1:
            update(0, N-1, 1, b-1, c, tree)
            nums[b-1] = c
            # print("nums", nums)
        else:
            print(show(0, N-1, 1, b-1, c-1, tree))
        # print("tree", tree)

solve()