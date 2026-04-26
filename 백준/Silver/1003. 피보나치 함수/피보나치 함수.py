n = int(input())
num_list = [int(input()) for _ in range(n)]

# enl : executed_number_list, (0, 1)이호출된 회수를 저장한 list
enl = [[1,0], [0,1]]
for i in range(41):
    enl.append([enl[-2][0] + enl[-1][0], enl[-2][1] + enl[-1][1]])

# for i in range(len(enl)):
#     print(i, enl[i])

for i in num_list:
    print(enl[i][0], enl[i][1])