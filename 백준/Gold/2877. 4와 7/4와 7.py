N = int(input())
hi = 2

tn = N
w = 1
while tn > hi:
  tn -= hi
  hi*= 2
  w += 1

tn -= 1
bin_tn = bin(tn)[2:].zfill(w)
# print(bin_tn)

ans = ['4' if s == '0' else '7' for s in bin_tn]
print(''.join(ans))