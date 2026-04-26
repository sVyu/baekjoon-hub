S = list(input().split())
# print(S)

ans = 0
for s in S:
    if s == '[':
        ans += 8
    elif s == ']':
        continue
    elif 48 <= ord(s[0]) <= 57: # 0~9 ascii code
        ans += 8
    else: # 문자열
        ans += len(s)+12
print(ans)