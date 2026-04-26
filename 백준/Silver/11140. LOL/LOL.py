for _ in range(int(input())):
    ss = input()
    if 'lol' in ss:
        print(0)
    else:
        check = False
        len_ss = len(ss)
        for i in range(len_ss):
            if ss[i] == 'l' and (i+2) <= len_ss-1 and ss[i+2] == 'l':
                print(1)
                check = True
                break
        if check:
            continue

        if ('lo' in ss) or ('ol' in ss) or ('ll' in ss):
            print(1)
        elif ('l' in ss) or ('o' in ss):
            print(2)
        else:
            print(3)