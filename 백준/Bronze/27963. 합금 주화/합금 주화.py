d1, d2, X = map(int, input().split())
d1, d2 = max(d1, d2), min(d1, d2)

# v : 부피, m : 질량
v = X/d1 + (100-X)/d2
print(100/v)