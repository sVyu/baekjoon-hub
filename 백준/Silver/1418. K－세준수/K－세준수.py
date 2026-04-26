import sys
input = sys.stdin.readline
n = int(input())
m = int(input())

num_list = [0 for _ in range(n+1)]
for div_num in range(2, n+1):
    if num_list[div_num] == 0:
        # for mul_num in range(1, n//div_num+1):
        #     idx = div_num * mul_num
        #     num_list[idx] = max(div_num, num_list[idx])
        for mul_idx in range(div_num, n+1, div_num):
            if mul_idx % div_num == 0:
                num_list[mul_idx] = div_num

ans = 0
for num in num_list:
    if num <= m:
        ans += 1
print(ans-1)
