import sys
input = sys.stdin.readline

n = int(input())
num_list = sorted(list(map(int, input().split())))
x = int(input())

p_left, p_right = 0, n-1
count = 0
# print(num_list)

while p_left != p_right:
    if num_list[p_left] + num_list[p_right] > x:
        p_right -= 1
    elif num_list[p_left] + num_list[p_right] < x:
        p_left += 1
    else:
        count += 1
        p_left += 1
        p_right -= 1
        if(p_left >= p_right): break

print(count)