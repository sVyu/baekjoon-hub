import sys
input = sys.stdin.readline

def is_palidrome(s, l, r):
    while l <= r:
        # print(l, r)
        if s[l] == s[r]:
            l += 1
            r -= 1
        else:
            break
    return [l, r]

def solve():
    for _ in range(int(input())):
        s = list(input().rstrip())
        # print("s", s)
        sl, sr = is_palidrome(s, 0, len(s)-1)

        if sl >= sr:
            print(0)
            continue

        pos = False
        for l, r in [[sl+1, sr], [sl, sr-1]]:
            tmp_l, tmp_r = is_palidrome(s, l, r)
            if tmp_l >= tmp_r:
                pos = True
                print(1)
                break

        if pos: continue
        print(2)

solve()