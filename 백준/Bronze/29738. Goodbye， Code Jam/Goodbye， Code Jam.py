import sys
input = sys.stdin.readline

# 등수
def cal_round(n):
    if n > 4500:
        return "Round 1"
    elif n > 1000:
        return "Round 2"
    elif n > 25:
        return "Round 3"
    else:
        return "World Finals"

for i in range(1, int(input())+1):
    print(f'Case #{i}: {cal_round(int(input()))}')