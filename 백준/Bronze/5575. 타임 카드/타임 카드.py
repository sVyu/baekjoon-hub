for _ in range(3):
    sh, sm, ss, fh, fm, fs = map(int, input().split())
    ans = (fh-sh)*3600 + (fm-sm)*60 + (fs-ss)
    print(ans//3600, (ans%3600)//60, (ans%3600)%60)