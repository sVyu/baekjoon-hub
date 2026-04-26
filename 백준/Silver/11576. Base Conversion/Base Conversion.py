A, B = map(int, input().split())
input()
k, mul_val = 0, 1

ns = list(map(int, input().split()))
for n in ns[::-1]:
    k += n*mul_val
    mul_val *= A

ans = []
while k > 0:
    ans.append(k % B)
    k //= B

print(*ans[::-1])