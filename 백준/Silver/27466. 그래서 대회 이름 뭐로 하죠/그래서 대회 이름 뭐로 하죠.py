N, M = map(int, input().split())
ss = list(input())[::-1]
# print(ss)

consonant = [chr(i) for i in range(65, 91) if chr(i) not in 'AEIOU']
# print(consonant)

ans = ''
c_check, cnt_a = False, 0
for idx in range(N):
    s = ss[idx]
    if not c_check:
        if (s in consonant):
            c_check = True
            ans += s
        continue

    if cnt_a < 2:
        if s == 'A':
            cnt_a += 1
            ans += 'A'
        continue

    if len(ans)+(N-idx) < M:
        ans = ''
        break
    else:
        ans += ''.join(ss[idx:idx+M-len(ans)])
        break

print('YES', ans[::-1], sep='\n') if len(ans) == M else print('NO')