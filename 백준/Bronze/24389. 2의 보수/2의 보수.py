N = int(input())
print(32 - len(str(bin(N ^ (~N + 1)))[4:]))