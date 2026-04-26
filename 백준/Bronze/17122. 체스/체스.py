import sys
input = sys.stdin.readline

num = int(input())
for _ in range(num):
    A, B = map(str, input().split())
    B = int(B)

    # ord(A) → 65, (B-1) // 8 은 각각의 줄 인덱스
    # 표기법1(A)에서 A1 → 66, 여기에 %2 적용하면 0, 표기법2(B)에서 1 → 0
    if((ord(A[0]) + int(A[1]))%2 == (((B-1) // 8) + (B%2) +1)%2): print("YES")
    else: print("NO")