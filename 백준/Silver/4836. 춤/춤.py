import sys
lines = sys.stdin.readlines()

def check_rule1(ss, i, len_ss):
    if not (((i >= 1) and ss[i-1] == 'jiggle') or\
            ((i >= 2) and ss[i-2] == 'jiggle')):
            if (i < len_ss-1):
                if (ss[i+1] != 'twirl'):
                    return False
            else:
                return False
    return True

for ss in lines:
    keep_rules = [True]*6
    # print(ss.rstrip())

    ss = ss.rstrip().split()
    len_ss = len(ss)
    # print('ss :', ss)

    # 1번
    for i in range(len_ss):
        if ss[i] == 'dip':
            keep_rule_1 = check_rule1(ss, i, len_ss)
            if not keep_rule_1:
                keep_rules[1] = False
                break

    # 2번
    if (len_ss < 3) or (ss[-3:] != ['clap', 'stomp', 'clap']):
        keep_rules[2] = False

    # 3번
    if ('twirl' in ss) and ('hop' not in ss):
        keep_rules[3] = False

    # 4번
    if ss[0] == 'jiggle':
        keep_rules[4] = False

    # 5번
    if 'dip' not in ss:
        keep_rules[5] = False

    idx_break_rules = [i for i in range(1, 6) if not keep_rules[i]]
    # print("idxs_", idx_break_rules)

    if not idx_break_rules:
        print(f'form ok: ', end='')
        print(*ss, end='')
    else:
        if len(idx_break_rules) == 1:
            print(f'form error {idx_break_rules[0]}: ', end='')
        else:
            print(f'form errors ', end='')
            print(*idx_break_rules[:-1], sep=', ', end=' ')
            print(f'and {idx_break_rules[-1]}: ', end='')

        for i in range(len_ss):
            if ss[i] == 'dip':
                if not check_rule1(ss, i, len_ss):
                    print('DIP ', end='')
                else:
                    print('dip ', end='')
            else:
                print(f'{ss[i]} ', end='')
    print()