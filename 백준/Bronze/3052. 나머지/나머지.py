import sys
input = sys.stdin.readline

remainder_list, ans = [0] * 42, 0
for _ in range(10):
    remainder_list[int(input())%42] += 1
for i in remainder_list:
    if i != 0 : ans += 1

print(ans)