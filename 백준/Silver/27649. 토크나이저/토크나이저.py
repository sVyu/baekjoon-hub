from collections import deque

def solve():
    q = deque(input().split())
    # print(q)

    new_q = deque()
    while q:
        w = q.popleft()
        pre_idx, idx = 0, 0
        len_w = len(w)

        while idx <= len_w-1:
            if w[idx] in ['<', '>', '&', '|', '(', ')']:
                if pre_idx != idx:
                    new_q.append(w[pre_idx:idx])
                    # print("new_q", new_q)
                # print(w, idx, pre_idx, idx)

                if w[idx] == '<':
                    new_q.append('<')
                    pre_idx = idx+1
                elif w[idx] == '>':
                    new_q.append('>')
                    pre_idx = idx+1
                elif w[idx] == '&':
                    new_q.append('&&')
                    pre_idx = idx+2
                    idx += 1
                elif w[idx] == '|':
                    new_q.append('||')
                    pre_idx = idx+2
                    idx += 1
                elif w[idx] == '(':
                    new_q.append('(')
                    pre_idx = idx+1
                elif w[idx] == ')':
                    new_q.append(')')
                    pre_idx = idx+1
            idx += 1
        if pre_idx != idx:
            new_q.append(w[pre_idx:idx])
    # print(new_q)

    while new_q:
        print(new_q.popleft(), end=' ')

solve()