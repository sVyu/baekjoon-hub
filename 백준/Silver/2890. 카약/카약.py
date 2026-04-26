import sys
input = sys.stdin.readline

R, C = map(int, input().split())
kayak_list = [list(input().rstrip()) for _ in range(R)]
# print(kayak_list)
rank_list = [[0, 0] for _ in range(R)]

rank_num = 0
for y in range(C-2, 0, -1):
    rank_check = False
    for x in range(R):
        # print(x, y)
        # print(rank_list)
        if kayak_list[x][y] != '.':
            if rank_list[x][1] == 0:
                rank_list[x][0] = int(kayak_list[x][y])
                if rank_check == False:
                    rank_check = True
                    rank_num += 1

                rank_list[x][1] = rank_num

rank_list = sorted(rank_list, key=lambda x:(x[0]))
# print(rank_list)
for num, rank in rank_list:
    if num != 0: print(rank)