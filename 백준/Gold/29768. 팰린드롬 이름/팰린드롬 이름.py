N, K = map(int, input().split())

ans = 'a'*(N-K+1)
for i in range(K-1):
    ans += chr(98+i)

print(ans)