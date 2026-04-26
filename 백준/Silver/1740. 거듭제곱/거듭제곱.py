N = int(input())
ans, mul_val = 0, 1

for n in format(N, "b")[::-1]:
    ans += int(n) * mul_val
    mul_val *= 3
print(ans)