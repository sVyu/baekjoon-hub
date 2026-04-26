from collections import defaultdict

fruits = defaultdict(int)
for _ in range(int(input())):
    f, n = map(str, input().split())
    fruits[f] += int(n)

print("YES" if 5 in fruits.values() else "NO")