import sys
input = sys.stdin.readline

N = int(input())
students_list = [list(map(int, input().split())) for _ in range(N)]
students_list = sorted(students_list, key=lambda x:(-x[2]))
# for x in range(N):
#     print(students_list[x])

if students_list[0][0] == students_list[1][0]:
    overlapped_country = students_list[0][0]
    for idx in range(2, N):
        if students_list[idx][0] != overlapped_country:
            break
else:
    idx = 2

for country, students_num, score in [students_list[0], students_list[1], students_list[idx]]:
    print(country, students_num)