import sys

M, N, Q = map(int, input().split())
a = list(map(int, input().split()))

ans = [1]*N
for i in range(1, M+1):
    print("? {0} {1}".format(i, i))
    sys.stdout.flush()
    tmp = int(input())
    ans[i-1] = (tmp % a[i-1]+1)

print("!", *ans, sep =' ')
sys.stdout.flush()