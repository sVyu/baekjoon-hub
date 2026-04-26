N, A, B = map(int, input().split())
A, B = min(A, B), max(A, B)
cnt = 1
while True:
    if (A % 2 == 1) and ((B-A) == 1):
        print(cnt)
        break
    else:
        A = max(1, (A+(A%2))//2)
        B = max(2, (B+(B%2))//2)

    cnt += 1