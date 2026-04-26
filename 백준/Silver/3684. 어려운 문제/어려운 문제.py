T = int(input())
ns = [-1]*(2*T)

for i in range(T):
    ns[2*i] = int(input())
# print(ns)

for a in range(10001):
    for b in range(10001):
        for i in range(1, 2*T):
            if i % 2:
                ns[i] = (a*ns[i-1]+b) % 10001
                if i == 2*T-1:
                    print(*[ns[k] for k in range(1, 2*T, 2)], sep='\n')
                    exit()
            else:
                if ns[i] != (a*ns[i-1]+b) % 10001:
                    break