import sys
input = sys.stdin.readline

def init(g, foods, idx):
    # print("now : ", foods, idx)
    if foods[idx] not in g:
        g[foods[idx]] = dict()

    foods[0] -= 1
    if foods[0] > 0:
        init(g[foods[idx]], foods, idx+1)

def show(g, depth):
    g = sorted(g.items(), key=lambda x:(x[0]))
    for key, next_g in g:
        print('--'*depth, key, sep='')
        show(next_g, depth+1)

def solve():
    N = int(input())
    g = dict()

    # 입력 받고 초기화
    for _ in range(N):
        foods = list(input().split())
        foods[0] = int(foods[0])
        init(g, foods, 1)
        # print("total_g", g)
    
    # 예제 출력과 같은 format으로 출력
    show(g, 0)

solve()