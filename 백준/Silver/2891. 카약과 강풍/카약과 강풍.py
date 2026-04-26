import sys
input = sys.stdin.readline

N, S, R = map(int, input().split())
broken_team = set(map(int, input().split()))
extra_team = set(map(int, input().split()))

broken_team_list = list(broken_team - extra_team)
extra_team_list = list(extra_team - broken_team)
# print(broken_team_list)
# print(extra_team_list)

broken_kayak_list = [0] * (N+1)
for idx in broken_team_list:
    broken_kayak_list[idx] = 1

for idx in extra_team_list:
    if broken_kayak_list[idx-1] == 1:
        broken_kayak_list[idx-1] = 0
    elif idx < N and broken_kayak_list[idx+1] == 1:
        broken_kayak_list[idx+1] = 0

# print(broken_kayak_list)
print(sum(broken_kayak_list))