import sys
input = sys.stdin.readline

for _ in range(int(input())):
    num = int(input())
    check = False
    if num % 2 == 0 : check = True
    else:
        div_num = 3
        while div_num <= 1000000:
            if num % div_num == 0:
                check = True
                break
            div_num += 2
    if check == True: print("NO")
    else: print("YES")