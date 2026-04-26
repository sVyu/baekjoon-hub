A, B = map(int, input().split())
if A <= B: print((A+B)*(B-A+1)//2)
else: print((A+B)*(A-B+1)//2)