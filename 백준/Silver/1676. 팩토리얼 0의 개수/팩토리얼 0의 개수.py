num = int(input())
count_5 = 0

for i in range(5, num+1):
    tmp_num = i
    
    while tmp_num % 5 == 0:
        tmp_num //= 5
        count_5 += 1

print(count_5)