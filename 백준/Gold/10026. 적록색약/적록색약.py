import sys
sys.setrecursionlimit(10**6)

n = int(input())
rgb_list = [list(str(input())) for _ in range(n)]
rgb_check_list = [[0] * n for _ in range(n)]
case_list = ['R', 'G', 'B', 'RG']
result_list = [0] * 4

# 적록색약 아닌 경우
def dfs(rgb_list, x, y, z):
    if((x <= -1) | (y <= -1) | (x >= n) | (y >= n)):
        return False
    
    if(z == 'RG'):
        if(rgb_check_list[x][y] == 0) & ((rgb_list[x][y] == 'R') | (rgb_list[x][y] == 'G')):
            rgb_check_list[x][y] = 1

            dfs(rgb_list, x-1, y, z)
            dfs(rgb_list, x, y-1, z)
            dfs(rgb_list, x+1, y, z)
            dfs(rgb_list, x, y+1, z)
            return True

    elif(rgb_check_list[x][y] == 0) & (rgb_list[x][y] == z):
        rgb_check_list[x][y] = 1
        
        # print(rgb_check_list)
        # os.system("pause")

        dfs(rgb_list, x-1, y, z)
        dfs(rgb_list, x, y-1, z)
        dfs(rgb_list, x+1, y, z)
        dfs(rgb_list, x, y+1, z)
        return True
    return False

for k in case_list:
    if(k == 'RG'): # RG
        rgb_check_list = [[0] * n for _ in range(n)]

    for i in range(n):      # point index : (i, j)
        for j in range(n):
            if(dfs(rgb_list, i, j, k) == True):
                # print(i, j)
                result_list[case_list.index(k)] += 1

# print(result_list)
print(sum(result_list[:3]), sum(result_list[2:]))