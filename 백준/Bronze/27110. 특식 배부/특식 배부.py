N = int(input())
ABC = list(map(int, input().split()))
print(sum([min(abc, N) for abc in ABC]))