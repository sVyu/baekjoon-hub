input_list = list(input())
ppap_stack = []
ppap_list = list('PPAP')

for i in range(len(input_list)):
    ppap_stack.append(input_list[i])

    # ppap_stack의 길이가 4(PPAP)이상일 때
    if(len(ppap_stack) >= 4):
        if ppap_stack[-4:] == ppap_list:
            for _ in range(3):
                ppap_stack.pop()
    # print(i, ppap_stack)

if ppap_stack == ['P'] : print("PPAP")
else: print("NP")