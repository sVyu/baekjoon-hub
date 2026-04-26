def solve():
    s = input()
    # print(s)

    ans = []
    for i in range(0, len(s)-2):
        for j in range(i+1, len(s)-1):
            ans.append(s[:i+1][::-1] + s[i+1:j+1][::-1] + s[j+1:][::-1])

    print(sorted(ans)[0])

solve()