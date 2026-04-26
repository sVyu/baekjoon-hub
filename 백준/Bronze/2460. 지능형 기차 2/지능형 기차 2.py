import sys
input = sys.stdin.readline

max, number_of_humans = 0, 0
for _ in range(10):
    sub_num, add_num = map(int, input().split())
    number_of_humans -= sub_num - add_num
    if max < number_of_humans :
        max = number_of_humans

print(max)