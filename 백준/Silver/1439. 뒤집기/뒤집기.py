import math

num = list(map(int, input()))
# print(num)

check = 0
number_statement = num[0]
for i in range(1, len(num)):
    if(num[i] != number_statement):
        check += 1
        number_statement = num[i]

print(math.ceil(check/2))
