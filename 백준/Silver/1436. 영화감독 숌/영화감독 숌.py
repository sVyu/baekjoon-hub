# 비효율적이지만 10000 이하의 input이면 충분히 가능..할 듯
num = int(input())
count = 0
value = 665
while True:
    value += 1
    
    if('666' in str(value)):
        count += 1
    if(count == num):
        print(value)
        break