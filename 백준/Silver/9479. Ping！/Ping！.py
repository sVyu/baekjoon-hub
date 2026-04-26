def t(n):
    if n: return 0
    else: return 1

def solve():
    ss = input()
    while ss != '0':
        ss = list(map(int, ss))
        len_ss = len(ss)
        target = [0]*(len_ss)
        ans = []

        for i in range(1, len_ss):
            if ss[i] != target[i]:
                for j in range(i, len_ss, i):
                    target[j] = t(target[j])
                ans.append(i)
        # print(target)
        print(*ans)

        ss = input()

solve()