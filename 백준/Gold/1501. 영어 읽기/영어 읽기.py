import sys
input = sys.stdin.readline
from collections import defaultdict

def cnt_arr(arr):
    cnt = [0]*52
    for w in arr:
        ord_w = ord(w)
        # 대문자인 경우
        if ord_w - 97 < 0:
            cnt[ord_w-65] += 1
        # 소문자인 경우
        else:
            # -97+26 == -71
            cnt[ord_w-71] += 1

    return cnt

def solve():
    N = int(input())
    words = dict()
    for _ in range(N):
        word = list(input().rstrip())
        # print(word)

        # cnt = cnt_arr(word[1:-1])
        cnt = cnt_arr(word)
        # print(cnt[:26])
        # print(cnt[26:])

        key_word = word[0]+word[-1]
        if not key_word in words:
            words[key_word] = defaultdict(int)
        words[key_word][tuple(cnt)] += 1
    # print(words)

    M = int(input())
    for _ in range(M):
        targets, ans = list(input().rstrip().split()), 1

        for t in targets:
            key_word = t[0]+t[-1]
            cnt = cnt_arr(t)
            try:
                ans *= words[key_word][tuple(cnt)]
            except KeyError:
                ans = 0
                break

        print(ans)

solve()