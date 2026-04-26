cnt = 0
while True:
    s = input()
    if s == '문제':
        cnt += 1
    elif s == '고무오리':
        if cnt == 0:
            cnt += 2
        else:
            cnt -= 1
    elif s == '고무오리 디버깅 끝':
        break

print("고무오리야 사랑해" if not cnt else "힝구")