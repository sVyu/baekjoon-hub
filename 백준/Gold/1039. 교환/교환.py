import itertools
from collections import deque

def return_num(num_list:list):
    mul_val = 1
    return_val = 0
    while num_list:
        return_val += num_list.pop() * mul_val
        mul_val *= 10
    return return_val

def solve():
    N, K = map(int, input().split())
    N = list(map(int, str(N)))
    # print(N)
    len_N = len(N)

    que = deque()
    que.append(N)

    k = 0
    while que and k < K:
        # print("~~~~~", k)
        num_set = set()
        for _ in range(len(que)):
            n = que.popleft()
            # print(n)

            for idxs in itertools.combinations([i for i in range(0, len_N)], 2):
                next_n = n[:]
                # print(idxs)
                next_n[idxs[0]], next_n[idxs[1]] = next_n[idxs[1]], next_n[idxs[0]]
                if next_n[0] != 0:
                    # print("next_n", next_n)
                    tuple_next_n = tuple(next_n)
                    if tuple_next_n not in num_set:
                        num_set.add(tuple_next_n)
                        que.append(next_n)
        # print(num_set, que)
        k += 1

    # print(k, que)
    if k != K or not que:
        ans = -1
    else: # k == K and que
        que = list(que)
        for idx in range(len(que)):
            que[idx] = return_num(que[idx])
        ans = sorted(que)[-1]
    print(ans)

solve()