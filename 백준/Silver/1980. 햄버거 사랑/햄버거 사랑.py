import sys
input = sys.stdin.readline

n, m, t = map(int, input().split())
if n >= m: max_nm, min_nm = n, m
else: max_nm, min_nm = m, n

min_time = 10000
max_hamburger = 10000
# i : 먹는 시간이 적게 드는 햄버거의 개수
for i in range(t//min_nm, -1, -1):
    sum_hamburger = 0
    res_t = t - i * min_nm

    # other_hamburger : 다른(시간이 많이 드는) 햄버거의 개수
    other_hamburger = res_t // max_nm
    res_t %= max_nm
    sum_hamburger = i + other_hamburger

    if min_time > res_t:
        min_time = res_t
        max_hamburger = sum_hamburger

print(max_hamburger, min_time)