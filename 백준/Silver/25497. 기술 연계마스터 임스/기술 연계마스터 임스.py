N = int(input())
cc = list(input())
LS = []
SS = []

ans = 0
for c in cc:
  if c in "123456789":
    ans += 1
  elif c == "L":
    LS.append(c)
  elif c == "S":
    SS.append(c)
  elif c == "R":
    if LS:
      ans += 1
      LS.pop()
    else:
      break
  else:
    if SS:
      ans += 1
      SS.pop()
    else:
      break

print(ans)