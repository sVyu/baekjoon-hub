n = list(int(input()) for _ in range(5))
print((-n[0])*n[2] + n[3] + n[1]*n[4] if n[0] < 0 else (n[1]-n[0])*n[4])