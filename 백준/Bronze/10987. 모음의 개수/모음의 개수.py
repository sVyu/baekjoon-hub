str_list = list(input())
sum = 0
for alphabet in str_list:
    if alphabet in ['a','e','i','o','u']:
        sum += 1
        
print(sum)