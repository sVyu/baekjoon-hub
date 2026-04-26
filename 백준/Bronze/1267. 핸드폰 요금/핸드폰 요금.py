import sys
import math
input = sys.stdin.readline

def yeong_sik(num):
    return math.ceil((num+1)/30)*10

def min_sik(num):
    return math.ceil((num+1)/60)*15

def solve():
    sum_yeong_sik, sum_min_sik = 0, 0
    n = int(input())
    talk_time_list = list(map(int, input().split())) 

    for i in range(n):
        sum_yeong_sik += yeong_sik(talk_time_list[i])
        sum_min_sik += min_sik(talk_time_list[i])

    if(sum_yeong_sik < sum_min_sik):
        print("Y", sum_yeong_sik)
    elif(sum_yeong_sik > sum_min_sik):
        print("M", sum_min_sik)
    else:
        print("Y M", sum_yeong_sik)

solve()