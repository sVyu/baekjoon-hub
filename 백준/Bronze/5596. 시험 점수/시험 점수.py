s = [list(map(int, input().split())) for _ in range(2)]
print(max(sum(s[0]), sum(s[1])))