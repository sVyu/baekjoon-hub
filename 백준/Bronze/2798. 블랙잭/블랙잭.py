N, M = map(int, input().split())
cards = sorted(list(map(int, input().split())))

def solve():
    max_sum = 0

    for i in range(N-2):
        if sum(cards[i:i+3]) > M:
            break

        for j in range(i+1, N-1):
            now_sum = cards[i] + cards[j]

            if now_sum + cards[j+1] > M:
                break

            # binary_search
            l, r = j+1, N-1
            while l <= r:
                # print(i, j, now_sum, l, r)
                mid = (l+r)//2
                final_sum = now_sum + cards[mid]

                if final_sum == M:
                    print(M)
                    return
                elif final_sum < M:
                    max_sum = max(max_sum, final_sum)
                    l = mid + 1
                else:
                    r = mid - 1

    print(max_sum)

solve()