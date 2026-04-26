S = input()
word_set = set()
len_S = len(S)

ans = 0
for i in range(len_S):
    for j in range(i, len_S):
        word = S[i:j+1]
        if word not in word_set:
            word_set.add(word)
            ans += 1
print(ans)