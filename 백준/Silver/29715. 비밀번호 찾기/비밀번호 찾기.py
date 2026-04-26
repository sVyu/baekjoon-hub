N, M = map(int, input().split())
X, Y = map(int, input().split())

certainly_knows = 0
uncertainly_knows = 0

def p(n, k):
    val = 1
    for a in range(n, n-k, -1):
        val *= a
    return val

for _ in range(M):
    a, b = map(int, input().split())
    if a != 0:
        certainly_knows += 1
    else:
        uncertainly_knows += 1

# rest
r = N-certainly_knows
tries = p(r, uncertainly_knows) * p(9-certainly_knows-uncertainly_knows, r-uncertainly_knows)
# print(tries)

print((tries*X) + ((tries-1)//3)*Y)