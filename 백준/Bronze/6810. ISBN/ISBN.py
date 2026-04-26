ans = 91
mul_num = 1
for _ in range(3):
    ans += int(input()) * mul_num

    if mul_num == 1:
        mul_num = 3
    else:
        mul_num = 1
print("The 1-3-sum is", ans)