N = int(input())
ns = list(map(int, input().split()))
T, P = map(int, input().split())

ans_t = 0
for n in ns:
    ans_t += n//T
    if n % T: ans_t += 1

print(ans_t)
print(N//P, N%P)