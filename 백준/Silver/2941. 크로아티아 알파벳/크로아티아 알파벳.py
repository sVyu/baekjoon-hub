def solve():
    s = input()
    ans, i, len_s = 0, 0, len(s)

    while i < len_s:
        if (i+1) < len_s:
            if s[i:i+2] in ["c=", "c-", "d-", "lj", "nj", "s=", "z="]:
                i += 1
            elif ((i+2) < len_s) and (s[i:i+3] == "dz="):
                i += 2

        i += 1
        ans += 1

    print(ans)

solve()