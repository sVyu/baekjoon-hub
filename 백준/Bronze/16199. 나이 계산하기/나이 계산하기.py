by, bm, bd = map(int, input().split())
sy, sm, sd = map(int, input().split())

# 만 나이
age = (sy-by-1)
if sm > bm or (sm == bm and sd >= bd):
    age += 1
print(age)

# 세는 나이, 연 나이
print(sy-by+1)
print(sy-by)