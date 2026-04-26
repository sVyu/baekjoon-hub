n = int(input())
dp_list = [0]*(n+1)
dp_list[0], dp_list[1] = 1, 1

for i in range(2, n+1):
    dp_list[i] = (dp_list[i-1] + 2*dp_list[i-2]) % 10007

print(dp_list[n])