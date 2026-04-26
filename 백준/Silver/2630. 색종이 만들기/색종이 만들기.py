import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

def count_color_paper(n, ny, nx, graph):
    global w_count, b_count
    first_color_val = graph[ny][nx]
    diff_color_check = False

    # diff_color_check == False <- all_same_color ! 
    for y in range(ny, ny+n):
        for x in range(nx, nx+n):
            if graph[y][x] != first_color_val:
                diff_color_check = True
                break
        if diff_color_check == True: break

    if diff_color_check : # True
        n //= 2
        count_color_paper(n, ny, nx, graph)
        count_color_paper(n, ny, nx+n, graph)
        count_color_paper(n, ny+n, nx, graph)
        count_color_paper(n, ny+n, nx+n, graph)
    else: # False
        if first_color_val == 0: w_count += 1
        else: b_count += 1

def solve():
    n = int(input())
    graph = [list(map(int, input().split())) for _ in range(n)]
    global w_count, b_count
    w_count, b_count = 0, 0
    # print(graph)

    count_color_paper(n, 0, 0, graph)
    print(w_count, b_count, sep='\n')

solve()