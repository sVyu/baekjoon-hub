import sys
input = sys.stdin.readline

n = int(input())
n_list = list(map(int, input().split()))
m = int(input())
m_list = list(map(int, input().split()))

m_set = dict()
for i in range(n):
    if n_list[i] in m_set.keys():
        m_set[n_list[i]] += 1
    else: m_set[n_list[i]] = 1
# print(m_set)

for i in range(m):
    if m_list[i] in m_set.keys():
        print(m_set[m_list[i]], end = ' ')
    else: print(0, end = ' ')