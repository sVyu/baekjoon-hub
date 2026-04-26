N = int(input())
ns = [0]*(N+1)
for i in range(N):
    ns[int(input())] = i+1
print(*ns[1:], sep='\n')