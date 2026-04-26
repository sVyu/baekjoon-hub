import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(3^13)+1)

global ans
ans = 0
N = int(input())

def btr(ss, idx, sign, tmp_s, tot_sum, len_ss):
    global ans
    if idx >= len_ss:
        # print('aa', tot_sum, sign, tmp_s)
        tot_sum += sign*tmp_s
        # print("now", tot_sum)
        for n in [2, 3, 5, 7]:
            if (not tot_sum) or (tot_sum % n == 0):
                ans += 1
                return
    else:
        btr(ss, idx+1, 1, ss[idx], tot_sum+sign*tmp_s, len_ss)
        btr(ss, idx+1, -1, ss[idx], tot_sum+sign*tmp_s, len_ss)
        btr(ss, idx+1, sign, tmp_s*10+ss[idx], tot_sum, len_ss)

for i in range(1, N+1):
    ss = list(map(int, input().rstrip()))
    # print('ss', ss)
    ans = 0
    btr(ss, 1, 1, ss[0], 0, len(ss))
    print(f'Case #{i}: {ans}')