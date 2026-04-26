num = int(input())
num_list = sorted(list(map(int, input().split())))

if(sum(num_list) % 3) != 0:
    print("NO")
else:
    odd_number_count = 0
    for i in range(num):
        odd_number_count += (num_list[i] // 2)

    if(odd_number_count >= (sum(num_list)//3)):
        print("YES")
    else: print("NO")