from collections import deque

def q_append_check(next, ns_set, q):
    if next:
        next = tuple(next)
        if next not in ns_set:
            ns_set.add(next)
            q.append(next)

def solve():
    q = deque([list(map(int, input().split()))])
    # print(q)
    ns_set = set(tuple(q[0]))
    # print(ns_set)

    while q:
        ns = q.popleft()
        if ns[0] == ns[1] == ns[2]:
            print(1)
            return

        next = []
        if ns[0] > ns[1]:   next = [ns[0]-ns[1], 2*ns[1], ns[2]]
        elif ns[0] < ns[1]: next = [2*ns[0], ns[1]-ns[0], ns[2]]
        q_append_check(next, ns_set, q)

        next = []
        if ns[0] > ns[2]:   next = [ns[0]-ns[2], ns[1], 2*ns[2]]
        elif ns[0] < ns[2]: next = [2*ns[0], ns[1], ns[2]-ns[0]]
        q_append_check(next, ns_set, q)

        next = []
        if ns[1] > ns[2]:   next = [ns[0], ns[1]-ns[2], 2*ns[2]]
        elif ns[1] < ns[2]: next = [ns[0], 2*ns[1], ns[2]-ns[1]]
        q_append_check(next, ns_set, q)

    print(0)

solve()