import sys
input = sys.stdin.readline

def index_binary_search(n_list, num, top, bot):
    while bot <= top:
        mid = (top+bot) // 2
        if n_list[mid] == num:
            max, min = find_max_min_index(n_list, num, mid)
            return max - min + 1
        elif num > n_list[mid]: return index_binary_search(n_list, num, top, mid+1)
        else: return index_binary_search(n_list, num, mid-1, bot)
    return 0

def find_max_min_index(n_list, num, index):
    max, min = index, index
    while min > 0:
        if n_list[min-1] == num: min -= 1
        else: break
    while max < len(n_list)-1:
        if n_list[max+1] == num: max += 1
        else: break
    return max, min

def solve():
    n = int(input())
    n_list = sorted(list(map(int, input().split())))
    # print(n_list)
    m = int(input())
    m_list = list(map(int, input().split()))

    for i in range(m):
        # print("m_list[i]:", m_list[i])
        print(index_binary_search(n_list, m_list[i], n-1, 0), end=' ')

solve()