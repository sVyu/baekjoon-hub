import sys
input = sys.stdin.readline

for _ in range(int(input())):
    min_even_num, sum_even_num = 100, 0
    num_list = list(map(int, input().split()))

    for i in num_list:
        if i % 2 == 0:
            sum_even_num += i
            if min_even_num > i:
                min_even_num = i
    
    print(sum_even_num, min_even_num)