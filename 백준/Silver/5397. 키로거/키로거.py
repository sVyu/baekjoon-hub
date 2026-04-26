import sys
input = sys.stdin.readline

for _ in range(int(input())):
    word_list = list(input().rstrip())
    pw_stack, temp_stack = [], []

    for i in range(len(word_list)):
        if word_list[i] == '<':
            if not pw_stack: continue
            else: temp_stack.append(pw_stack.pop())
        elif word_list[i] == '>':
            if not temp_stack: continue
            else: pw_stack.append(temp_stack.pop())
        elif word_list[i] == '-':
            if not pw_stack: continue
            else: pw_stack.pop()
        else: pw_stack.append(word_list[i])

    while temp_stack:
        pw_stack.append(temp_stack.pop())

    print(*pw_stack, sep='')