A, B = map(int, input().split())

K = min(max(A-1, 0), B)
print(2*K+1)