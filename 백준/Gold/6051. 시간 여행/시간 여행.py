import sys
input = sys.stdin.readline
def solve():
    N = int(input())
    # ns 내 원소 : 쿼리를 진행했을 때 [마지막 원소, 쿼리 상 직전 원소가 추가(a)된 쿼리 번호]
    ns = [[-1, -1] for _ in range(N+1)]

    for i in range(1, N+1):
        cmd = input().rstrip()
        if cmd[0] in "at":
            K = int(cmd.split()[1])
            if cmd[0] == 'a':
                ns[i] = [K, i-1]
            else: # 't'
                ns[i] = ns[K-1]
        else: # 's'
            ns[i] = ns[ns[i-1][1]]

        print(ns[i][0])
    # print(ns)

solve()