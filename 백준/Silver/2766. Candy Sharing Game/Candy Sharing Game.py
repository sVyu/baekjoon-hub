def end_check(ns, N):
    end = True
    for i in range(1, N):
        if ns[0] != ns[i]:
            end = False
            break
    return end

def solve():
    import sys
    input = sys.stdin.readline

    while True:
        N = int(input())
        if N == 0:
            break

        rounds = 0
        ns = [int(input()) for _ in range(N)]
        
        while not end_check(ns, N):
            tmp_ns = [0]*N
            for i in range(N):
                tmp_ns[i] -= ns[i] //2
                tmp_ns[(i+1)%N] += ns[i]//2

            for i in range(N):
                ns[i] += tmp_ns[i]
                if ns[i] % 2 != 0:
                    ns[i] += 1

            rounds += 1

        print(rounds, ns[0])

solve()