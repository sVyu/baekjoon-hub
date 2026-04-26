import sys
input = sys.stdin.readline

n, m = map(int, input().split())
pwd_dict = dict()
for _ in range(n):
    domain, pwd = map(str, input().rstrip().split())
    # print(domain, pwd)
    pwd_dict[domain] = pwd

for _ in range(m):
    print(pwd_dict[input().rstrip()])