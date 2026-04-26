import sys
import math
input = sys.stdin.readline
num = int(input())

# 소수 체크 함수
def prime_check(num):
    if(num == 1): return False
    elif(num == 2): return True
    elif(num % 2 == 0): return False
    else:
        for i in range(3, math.floor(math.sqrt(num))+1, 2):
            if(num % i == 0):
                return False
        return True

def solve():
    for _ in range(num):
        n = int(input())
        if n == 4:
            print(2, 2)
        else:
            # 찾았는지 체크용 변수
            find_check = False
            index = 0
            # n//2 랑 같거나 작으면서 가장 가까운 소수의 인덱스를 찾아야 함
            for i in range(n//2, 2, -1):
                if(i in prime_list):
                    index = prime_list.index(i)
                    break

            # index_1은 index 포함 왼쪽, index_2는 index포함 오른쪽
            index_2 = index
            for index_1 in range(index, -1, -1):
                # for index_2 in range(index_1, len(prime_list), 1):
                while True :
                    # 숫자 조합을 찾은 경우
                    if(prime_list[index_1] + prime_list[index_2] == n):
                        print(prime_list[index_1], prime_list[index_2])
                        find_check = True
                        break
                    # 두 숫자의 합이 n보다 커진 경우
                    elif(prime_list[index_1] + prime_list[index_2] > n):
                        index_2 -= 1
                        break
                    # 아직 못 찾은 경우
                    else: index_2 += 1
                
                if(find_check): break

prime_list = []
for i in range(3, 10000-2, 2):
    if(prime_check(i) == True):
        prime_list.append(i)
solve()