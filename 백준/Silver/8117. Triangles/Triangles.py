import sys
input = sys.stdin.readline

def solve():
  arr = []
  while True:
    N = int(input())
    if N == 0:
      break
    arr.append(N)

  len_arr = len(arr)
  arr.sort()

  for i in range(len_arr-2):
    for j in range(i+1, len_arr-1):
      for k in range(j+1, len_arr):
        if (arr[i]+arr[j]) > arr[k]:
          print(arr[i], arr[j], arr[k])
          return
  
  print("NIE")

solve()