def r(N):
    return int((N*10+5)//10)

N, K = map(int, input().split())
ns = list(map(float, input().split()))
# print(ns)

pre_p = [(1-K)*1000, K*1000]
now_p = [0, 0]
for _ in range(N):
    pp1, pp2 = pre_p
    np1 = (pp1*ns[0] + pp2*ns[2])
    np2 = (pp1*ns[1] + pp2*ns[3])
    now_p = [np1, np2]
    pre_p = now_p

print(r(now_p[0]), r(now_p[1]), sep='\n')