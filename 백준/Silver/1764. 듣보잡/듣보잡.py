import sys
n, m = map(int, input().split())

# 듣잡 dict
not_heard_dict = {}
for i in range(n):
    name = sys.stdin.readline().rstrip()
    not_heard_dict[name] = i
# 정렬
not_heard_dict = sorted(not_heard_dict.items(), key=lambda x:(x[0]))

# 보잡 dict
not_seen_dict = {}
for i in range(m):
    name = sys.stdin.readline().rstrip()
    not_seen_dict[name] = i

# 듣보잡 list
not_heard_seen_list = []
for i in range(min([n, m])):
    if(not_heard_dict[i][0] in not_seen_dict):
        not_heard_seen_list.append(not_heard_dict[i][0])

# 듣보잡의 수와 그 명단을 사전순으로 출력(위에서 이미 정렬을 했으므로 사전순으로 출력됨)
print(len(not_heard_seen_list))
for i in range(len(not_heard_seen_list)): print(not_heard_seen_list[i])