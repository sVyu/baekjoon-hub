import math

num = int(input())
num_list = list(map(int, input().split()))

def prime_check(value):
    if(value == 1): return False
    elif(value == 2): return True
    elif(value %2 == 0): return False
    else:
        for i in range(3, math.floor(math.sqrt(value))+1, 2):
            if(value % i == 0):
                return False
        return True

count = 0
for i in range(num):
    if(prime_check(num_list[i]) == True):
        count += 1

print(count)