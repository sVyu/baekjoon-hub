num = int(input())
num_list = [input().split() for _ in range(num)]

# 유클리드 호제법
def gcd (a, b):
    while b > 0:
        a, b = b, a%b
    return a

def lcm (a,b):
    return int(a * b / gcd(a,b))

for x in range(num):
    print(lcm(int(num_list[x][0]), int(num_list[x][1])))