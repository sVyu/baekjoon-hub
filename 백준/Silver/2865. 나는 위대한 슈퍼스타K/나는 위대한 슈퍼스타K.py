N, M, K = map(int, input().split())
vals = [0]*(N+1)

for _ in range(M):
    ns = list(input().split())
    for i in range(0, 2*N, 2):
        n = int(ns[i])
        vals[n] = max(vals[n], float(ns[i+1]))

def r(n):
    return ((n*100+5)//10)/10

print(r(sum(sorted(vals, reverse=True)[:K])))