from collections import defaultdict, deque

def solve():
    N, K = map(int, input().split())

    if N >= K:
        print(N-K, 1, sep='\n')
        return

    q = deque([[N, 1]])
    limit = int(1e5)
    # print(limit)
    # 모든 경우를 체크해야 하므로 visited는 없음
    visited = [False]*(limit+1)
    visited[N] = True

    ans = 1
    while q:
        num_dict = defaultdict(int)

        for _ in range(len(q)):
            key, val = q.popleft()
            # num_dict[key] += val

            if key+1 <= limit and not visited[key+1]:
                num_dict[key+1] += val
            if key-1 >= 0 and not visited[key-1]:
                num_dict[key-1] += val
            if key*2 <= limit and not visited[key*2]:
                num_dict[key*2] += val

        # target 숫자 K가 있으면
        if K in num_dict:
            print(ans, num_dict[K], sep='\n')
            break

        for key, val in num_dict.items():
            q.append([key, val])
            visited[key] = True
        # print(num_dict)

        ans += 1

solve()