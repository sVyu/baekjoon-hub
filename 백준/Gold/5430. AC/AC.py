import sys
input = sys.stdin.readline

def solve():
    for _ in range(int(input())):
        p = list(input().rstrip())
        n = int(input())
        nums = list(input().rstrip()[1:-1].split(','))
        # print(nums)

        # lr = left, right
        l, r = 0, n-1
        is_reversed = False
        pos = True
        for func in p:
            if func == 'R':
                is_reversed = not is_reversed

            else: #D
                n -= 1
                if is_reversed:
                    r -= 1
                else:
                    l += 1

            if n < 0:
                pos = False
                break

        if pos:
            print("[", ','.join(nums[l:r+1][::(-1) if is_reversed else 1]), "]", sep='')
        else:
            print("error")

solve()