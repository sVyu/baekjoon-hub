import sys
input = sys.stdin.readline

N, M = map(int, input().split())
words = set()

for _ in range(N):
  words.add(input().rstrip())

ans = 0
for _ in range(M):
  word = input().rstrip()
  if word in words:
    ans += 1

print(ans)