import sys
input = sys.stdin.readline

def dfs(graph, x, y, inc_xy, count, sum, ans_list):
    sum += graph[y][x] * 10**(5-count)
    count += 1

    if count == 6:
        if sum not in ans_list: ans_list.append(sum)
    else:
        for i in range(4):
            new_x, new_y = x + inc_xy[i][0], y + inc_xy[i][1]
            if 0 <= new_x < 5 and 0 <= new_y < 5:
                dfs(graph, new_x, new_y, inc_xy, count, sum, ans_list)

def solve():
    graph = [list(map(int, input().split())) for _ in range(5)]
    # print(graph)
    inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]
    ans_list = []

    for y in range(5):
        for x in range(5):
            dfs(graph, x, y, inc_xy, 0, 0, ans_list)

    print(len(ans_list))

solve()