import sys
input = sys.stdin.readline

def init(start, end, node, nums, tree):
    if(start == end):
        tree[node] = nums[start]
        return tree[node]

    mid = (start + end) // 2
    tree[node] = init(start, mid, node*2, nums, tree) + init(mid+1, end, node*2+1, nums, tree)
    return tree[node]

def sum_tree(start, end, node, left, right, tree):
    if (left > end) | (right < start): return 0;
    elif (left <= start) & (end <= right): return tree[node];

    mid = (start + end) // 2
    return sum_tree(start, mid, node*2, left, right, tree) + sum_tree(mid+1, end, node*2+1, left, right, tree)

def update(start, end, node, index, diff, tree):
    # if index < start | index > end: return;
    if (index < start) | (index > end): return;
    tree[node] += diff
    if (start == end): return;

    mid = (start + end) // 2
    update(start, mid, node*2, index, diff, tree)
    update(mid+1, end, node*2+1, index, diff, tree)

def solve():
    N, M, K = map(int, input().split())
    nums = [int(input()) for _ in range(N)]
    # print(nums)
    tree = [0]*(4*N)
    init(0, N-1, 1, nums, tree)
    # print(tree)

    for _ in range(M+K):
        a, b, c = map(int, input().split())
        if a == 1:
            update(0, N-1, 1, b-1, c-nums[b-1], tree)
            nums[b-1] = c
            # print("updated", tree)
        else:
            print(sum_tree(0, N-1, 1, b-1, c-1, tree))

solve()