s = input()
ans = 0
s_dict = {
    'A+' : 4.5,
    'A' : 4.0,
    'B+' : 3.5,
    'B' : 3.0,
    'C+' : 2.5,
    'C' : 2.0,
    'D+' : 1.5,
    'D' : 1.0,
    'F' : 0.0
}
cnt = 0
len_s = len(s)
i = 0

while i < len_s:
    if i+1 < len_s and s[i+1] == '+':
        ans += s_dict[s[i:i+2]]
        i += 2
    else:
        ans += s_dict[s[i]]
        i += 1
    cnt += 1

print(ans/cnt)