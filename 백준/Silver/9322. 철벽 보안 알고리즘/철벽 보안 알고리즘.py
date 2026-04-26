import sys
input = sys.stdin.readline

for _ in range(int(input())):
    n = int(input())
    dict_1, dict_2 = dict(), dict()
    # list_1/2 - public_key_1/2
    list_1 = list(map(str, input().split()))
    list_2 = list(map(str, input().split()))

    for idx in range(n):
        dict_1[list_1[idx]] = idx
        dict_2[list_2[idx]] = idx
    
    idx_list = [[0, 0] for _ in range(n)]
    for idx in range(n):
        idx_list[idx] = [dict_1[list_2[idx]], dict_2[list_2[idx]]]
    # print(idx_list)
    
    cryptogram_list = list(map(str, input().split()))
    # plain_text_list = []*n
    plain_text_list = [_]*n

    for idx in range(n):
        plain_text_list[idx_list[idx][0]] = cryptogram_list[idx_list[idx][1]]
    print(*plain_text_list)