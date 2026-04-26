N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]
dp = [[0]*(1 << N) for _ in range(N)]
all_visited = (1 << N)-1
inf = int(2e7)

def tsp(cur, visited):
    if visited == (all_visited):
        return board[cur][0] if board[cur][0] else inf

    if dp[cur][visited]:
        return dp[cur][visited]

    min_dist = inf
    for next_v in range(N):
        if not(visited & (1 << next_v)) and board[cur][next_v]:
            min_dist = min(min_dist, board[cur][next_v] + tsp(next_v, visited+(1 << next_v)))

    dp[cur][visited] = min_dist
    return min_dist

print(tsp(0, 1 << 0))