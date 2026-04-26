N = int(input())
ns = list(map(int, input().split()))
ans = sum(ns)+8*(N-1)
print(ans//24, ans%24)