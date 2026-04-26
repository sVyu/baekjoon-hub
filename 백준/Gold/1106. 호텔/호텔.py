import sys
input = sys.stdin.readline

C, N = map(int, input().split())
dp_list = [[0]*(C+1) for _ in range(N+1)]
dp_list[0] = [100000]*(C+1)
# print(dp_list)

for x in range(1, N+1):
    cost, num_of_client = map(int, input().split())
    for y in range(1, C+1):
        mul_val = 1
        while mul_val * num_of_client < y:
            mul_val += 1
        
        dp_list[x][y] = min(dp_list[x-1][y], mul_val * cost)
        if num_of_client <= y:
            dp_list[x][y] = min(dp_list[x][y], dp_list[x][y-num_of_client] + cost)

# for x in range(N+1):
#     print(dp_list)
print(dp_list[N][C])