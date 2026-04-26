i = 1
while True:
  n = int(input())
  if not n:
    break
  print(i)
  for s in sorted([input() for _ in range(n)]):
    print(s)
  i += 1