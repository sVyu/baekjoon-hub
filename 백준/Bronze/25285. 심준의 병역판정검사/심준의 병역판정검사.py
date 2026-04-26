import sys
input = sys.stdin.readline

def check_bmi(h, w):
    bmi = w / (h/100)**2
    if h < 140.1: return 6
    elif 140.1 <= h < 146: return 5
    elif 146 <= h < 159: return 4
    elif 159 <= h < 161:
        if 16.0 <= bmi < 35.0 : return 3
        else: return 4
    elif 161 <= h < 204:
        if 20.0 <= bmi < 25.0 : return 1
        elif 18.5 <= bmi < 20.0 or 25.0 <= bmi < 30.0: return 2
        elif 16.0 <= bmi < 18.5 or 30.0 <= bmi < 35.0: return 3
        else: return 4
    else: return 4

for _ in range(int(input())):
    h, w = map(int, input().split())
    print(check_bmi(h, w))