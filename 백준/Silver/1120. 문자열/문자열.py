A, B = map(str, input().split())
len_A, len_B = len(A), len(B)
ans = len_B

for i in range(0, len_B-len_A+1):
    same_alphabet = 0
    for j in range(len_A):
        if A[j] == B[i+j]:
            same_alphabet += 1
    ans = min(ans, len_A-same_alphabet)

print(ans)