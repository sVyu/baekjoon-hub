import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    num_list = list(map(int, input().split()))
    new_num_list = sorted(num_list)

    # 좌표 순서를 담은 dict
    seq_dict = {}
    seq_num = 0
    # print(type(seq_dict))

    for i in range(n):
        if new_num_list[i] in seq_dict: continue
        else:
            seq_dict[new_num_list[i]] = seq_num
            seq_num += 1

    for i in range(n):
        print(seq_dict[num_list[i]], end= ' ')

solve()