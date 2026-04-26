num_list = [int(input()) for _ in range(5)]
for x in range(5):
    if(num_list[x] < 40):
        num_list[x] = 40

print(int(sum(num_list)/5))