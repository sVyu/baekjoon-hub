n = int(input())
ans = 0
cmp_num, base_num, num_len = 9, 1, 1
while True:
    if n <= cmp_num:
        ans += (n-base_num+1)*num_len
        break
    else:
        ans += (cmp_num-base_num+1)*num_len
    cmp_num = cmp_num*10 + 9
    base_num *= 10
    num_len += 1
print(ans)