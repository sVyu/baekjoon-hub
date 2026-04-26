import sys

n, m = map(int, sys.stdin.readline().rstrip().split())
tree_height_list = sorted(list(map(int, sys.stdin.readline().rstrip().split())))
# print(tree_height_list)

# 이분 탐색
top, bot = tree_height_list[n-1], 0
while top >= bot:
    cutting_height = (top+bot)//2
    # print(cutting_height)

    sum = 0
    for i in range(n-1, -1, -1):
        if(tree_height_list[i] > cutting_height):
            sum += tree_height_list[i] - cutting_height
        else: break

    if(sum == m): break
    elif(sum > m): bot = cutting_height+1
    else: top = cutting_height-1

if(top < bot): print(top)
else: print(cutting_height)