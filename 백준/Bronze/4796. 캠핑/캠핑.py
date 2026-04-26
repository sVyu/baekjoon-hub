import sys
input = sys.stdin.readline

case_num = 1
while True:
    val_l, val_p, val_v = map(int, input().split())
    if val_l == 0: break
    else:        
        print("Case {0}: {1}".format(case_num, (val_v//val_p)*val_l + min(val_v%val_p, val_l)))
    case_num += 1