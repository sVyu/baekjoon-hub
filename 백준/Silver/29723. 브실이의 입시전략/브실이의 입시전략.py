N, M, K = map(int, input().split())

sub_dict = dict()
for _ in range(N):
    si, pi = input().split()
    pi = int(pi)
    sub_dict[si] = pi
# print(sub_dict)

now_sum = 0
for _ in range(K):
    si = input().rstrip()
    now_sum += sub_dict[si]
    del sub_dict[si]

# print(sub_dict)
# print(now_sum)
ns = sorted(sub_dict.values())
print(now_sum+sum(ns[:M-K]), now_sum+(sum(ns[-(M-K):]) if M-K else 0))