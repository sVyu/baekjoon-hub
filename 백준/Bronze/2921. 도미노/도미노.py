# 밑부분 + 윗부분
# sigma from k=1 to n, (k * (k+1)) + (k * (k+1))/2
n = int(input())
print(n*(n+1)*(n+2)//2)