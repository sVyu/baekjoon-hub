import sys
num = int(sys.stdin.readline())

def find_creator_num(num):
    if(num == 1000000): return 0

    for i in range(10):
        for j in range(10):
            for k in range(10):
                for a in range(10):
                    for b in range(10):
                        for c in range(10):
                            if(100001 * i + 10001*j + 1001*k + 101*a + 11*b + 2*c) == num:
                                return(100000 * i + 10000 * j + 1000*k + 100*a + 10*b + c)
                            elif(100000 * i + 10000 * j + 1000*k + 100*a + 10*b + c) >= num:
                                return 0

print(find_creator_num(num))