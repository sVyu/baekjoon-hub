T = int(input())
print(sum([1 if T == i else 0 for i in list(map(int, input().split()))]))