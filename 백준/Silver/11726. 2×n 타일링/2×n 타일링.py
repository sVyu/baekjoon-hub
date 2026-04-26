def factorial(num):
    value = 1
    for i in range(num, 1, -1):
        value *= i
    return value

sum = 0
num = int(input())
for i in range(num//2 +1):
    a = num - i*2
    # a + i 개의 땅 중에 a개를 선택하는 조합의 수
    sum += factorial(a+i)//(factorial(a)*factorial(i))

print(sum % 10007)