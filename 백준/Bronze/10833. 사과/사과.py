import sys
input = sys.stdin.readline

sum = 0
for _ in range(int(input())):
    students_num, schools_num = map(int, input().split())
    while schools_num >= 0:
        schools_num -= students_num
    # print(schools_num + students_num)
    sum += schools_num + students_num
print(sum)