num = int(input())
num_list = [int(input()) for _ in range(num)]

check = 0
for i in range(len(num_list)):
    if(num_list[i] == 1):
        check += 1

# 조건) num 은 홀수
if check > (num/2):
    print("Junhee is cute!")
else:
    print("Junhee is not cute!")