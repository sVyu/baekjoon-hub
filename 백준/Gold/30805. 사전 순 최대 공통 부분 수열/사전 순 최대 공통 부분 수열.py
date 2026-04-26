N = int(input())
ns = list(map(int, input().split()))
M = int(input())
ms = list(map(int, input().split()))
m_each_num_idxs = [[] for _ in range(101)]
for i in range(M):
    m_each_num_idxs[ms[i]].append(i) 
# print(m_each_num_idxs[:10])

set_ns = set(ns)
set_ms = set(ms)

# common_set
c_set = set_ns.intersection(set_ms)
cs = [False]*101
for c in c_set:
    cs[c] = True
# print(cs[:10])

m_idxs = []
ans = []
for n in ns:
    if cs[n]:
        for mi in range(M):
            if ms[mi] == n:
                if ans:
                    find = False

                    tmp_ans, tmp_m_idxs = [], []
                    while ans and ans[-1] < n:
                        tmp_ans.append(ans.pop())
                        tmp_m_idxs.append(m_idxs.pop())

                    # n을 조건에 부합해서 ans에 이어붙일 수 있다면 true
                    # 이분탐색 가능
                    for i in m_each_num_idxs[n]:
                        if m_idxs:
                            if i > m_idxs[-1]:
                                find = True
                                break
                        else:
                            find = True
                            break

                    if find:
                        ans.append(n)
                        m_idxs.append(i)
                    else:
                        while tmp_ans:
                            ans.append(tmp_ans.pop())
                            m_idxs.append(tmp_m_idxs.pop())
                else:
                    ans.append(n)
                    m_idxs.append(mi)
                break

print(len(ans))
if ans:
    print(*ans)