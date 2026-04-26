mul = 1
ans = 0
for n in list(map(int, input()))[::-1]:
    ans += n * mul
    mul *= 2
# print(ans)
ans *= 17

idx = 0
ans_num = []
while ans > 0:
    ans_num.append(ans % 2)
    ans //= 2
print(*ans_num[::-1], sep='')

# print("{0:b}".format(int(f'0b{int(input())}', 2)*17))