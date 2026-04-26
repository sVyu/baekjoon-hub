def solve():
    N = int(input())
    ns = [10001] + list(map(int, input().split()))
    idx = N
    now_val = ns[idx]

    for idx in range(N-1, -1, -1):
        if now_val > ns[idx]:
            now_val = ns[idx]
        else:
            break

    if idx == 0:
        print(-1)
        return

    new_ns = sorted(ns[idx:])
    now_val = new_ns[0]
    for n in new_ns:
        if ns[idx] > n:
            now_val = n
        else:
            break

    new_ns.remove(now_val)
    print(*ns[1:idx], now_val, *new_ns[::-1], sep=' ')

solve()