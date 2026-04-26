import sys
input = sys.stdin.readline

def init(start, end, node, nums, tree, check_child):
    # global cnt
    # cnt += 1
    if start == end:
        tree[node] = [nums[start], nums[start]]
        # cnt -= 1
        return tree[node]

    mid = (start+end)//2
    if check_child:
        tree[node][0] = min(init(start, mid, node*2, nums, tree, True)[0], init(mid+1, end, node*2+1, nums, tree, True)[0])
        tree[node][1] = max(init(start, mid, node*2, nums, tree, False)[1], init(mid+1, end, node*2+1, nums, tree, False)[1])
    return tree[node] # 놓친 부분

def show(start, end, node, left, right, tree):
    # global cnt
    # cnt += 1
    if (right < start) or (end < left): return [int(1e9), 1]
    # elif (start <= left) and (right <= end): # 틀린 부분 
    elif (left <= start) and (end <= right):
        return tree[node]

    mid = (start+end)//2
    left_child, right_child = show(start, mid, node*2, left, right, tree), show(mid+1, end, node*2+1, left, right, tree)
    return [min(left_child[0], right_child[0]), max(left_child[1], right_child[1])]

def cal_tree_len(N):
    tree_len = 1
    while tree_len < N:
        tree_len *= 2
    tree_len *= 2
    return tree_len

def solve():
    N, M = map(int, input().split())
    nums = [int(input()) for _ in range(N)]

    tree = [[0, 0] for _ in range(cal_tree_len(N))]
    # print("tree_len ", cal_tree_len(N))

    # global cnt
    # cnt = 0
    init(0, N-1, 1, nums, tree, True)
    # print(tree)

    for _ in range(M):
        l, r = map(int, input().split())
        print(*show(0, N-1, 1, l-1, r-1, tree))
    # print("cnt", cnt)

solve()