import sys
input = sys.stdin.readline

def binary_search(list, num):
    bot = 0
    top = len(list)-1
    while bot <= top:
        mid = (bot + top)//2
        if num < list[mid] : top = mid - 1
        elif num > list[mid] : bot = mid + 1
        else:
            print(1)
            return
    print(0)
    
n = input()
n_list = sorted(list(map(int, input().split())))
m = input()
m_list = list(map(int, input().split()))

for i in m_list:
    binary_search(n_list, i)