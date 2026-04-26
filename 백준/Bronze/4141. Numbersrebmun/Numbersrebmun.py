for _ in range(int(input())):
    s = list(input())
    # print(s)

    for i in range(len(s)):
        if s[i] in "AaBbCc":
            s[i] = 2
        elif s[i] in "DdEeFf":
            s[i] = 3
        elif s[i] in "GgHhIi":
            s[i] = 4
        elif s[i] in "JjKkLl":
            s[i] = 5
        elif s[i] in "MmNnOo":
            s[i] = 6
        elif s[i] in "PpQqRrSs":
            s[i] = 7
        elif s[i] in "TtUuVv":
            s[i] = 8
        else:
            s[i] = 9
    # print(s)

    print("YES") if s == s[::-1] else print("NO")