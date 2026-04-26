N = int(input())

cannon_balls_list = [0]*121
for i in range(1, 121):
    cannon_balls_list[i] = i*(i+1)*(i+2)//6
# print(cannon_balls_list)

dp_list = [i for i in range(N+1)]
# print(dp_list)

for idx in range(1, N+1):
    for sub_idx in cannon_balls_list:
        if sub_idx <= idx:
            dp_list[idx] = min(dp_list[idx], dp_list[idx - sub_idx]+1)
        else: break

print(dp_list[N])