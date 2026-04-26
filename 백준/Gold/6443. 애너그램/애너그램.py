import sys
input = sys.stdin.readline
import itertools
from collections import defaultdict

def c(rest_idxs, alpha_cnt_dict, alphas, alphas_idx, ans, anagrams):
    if rest_idxs:
        now_alpha = alphas[alphas_idx]
        for now_idxs in itertools.combinations(rest_idxs, alpha_cnt_dict[now_alpha]):
            for now_idx in now_idxs:
                ans[now_idx] = now_alpha
            selected = set(now_idxs)
            c([i for i in rest_idxs if i not in selected], alpha_cnt_dict, alphas, alphas_idx+1, ans, anagrams)
    else:
        anagrams.append(''.join(ans))

def solve():
    for _ in range(int(input())):
        t = sorted(list(input().rstrip()))
        len_t = len(t)
        rest_idxs = [i for i in range(len_t)]

        alpha_cnt_dict = defaultdict(int)
        for a in t:
            alpha_cnt_dict[a] += 1
        # print(alpha_cnt_dict)

        anagrams = []
        c(rest_idxs, alpha_cnt_dict, sorted(alpha_cnt_dict.keys()), 0, ['']*len_t, anagrams)
        print(*sorted(anagrams), sep='\n')

solve()