import sys
input = sys.stdin.readline

num_dict = dict()
ans = 0
# check
for _ in range(int(input())):
    ai, bi = map(int, input().split())
    if ai in num_dict:
        if bi == num_dict[ai]:
            ans += 1
        
    else:
        if bi == 0:
            ans += 1

    num_dict[ai] = bi

# 다 끝나고 다 0이어야 함
for bi in num_dict.values():
    if bi == 1:
        ans += 1

print(ans)