import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

# 결국엔 싸이클이 만들어진다 -> route : set()
def dfs(N, nums, i, visited, route, have_a_team):
    visited[i] = True

    if not visited[nums[i]]:    
        route.add(i)
        return_num, team_check = dfs(N, nums, nums[i], visited, route, have_a_team)
        have_a_team[i] = team_check
        # print(i, have_a_team)
        return [return_num, team_check] if i != return_num else [-1, 0]

    else:
        have_a_team[i] = 1 if (i == nums[i] or nums[i] in route) else 0

        # nums[i] : 싸이클이 처음으로 시작되는 숫자
        # 자기 자신으로 싸이클이 끝나면(팀이 되면) [nums[i], 0] 반환
        return [nums[i], have_a_team[i] if i != nums[i] else 0]

def solve():
    for _ in range(int(input())):
        N = int(input())
        nums = [0] + list(map(int, input().split()))

        visited = [False] * (N+1)
        have_a_team = [0] * (N+1)

        for i in range(N+1):
            if not visited[i]:
                dfs(N, nums, i, visited, set(), have_a_team)

        # print(visited)
        # print(heave_a_team)
        print(N+1 - sum(have_a_team))

solve()