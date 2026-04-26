mushrooms = [int(input()) for _ in range(10)]
# print(mushrooms)

now_val = 0
ans = -1
for m in mushrooms:
    now_val += m
    if abs(100-ans) >= abs(100-now_val):
        ans = now_val

print(ans)