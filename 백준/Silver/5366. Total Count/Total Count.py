import sys
input = sys.stdin.readline

words_dict, words_list = dict(), []
while True:
    word = input().rstrip()
    if word == '0':
        sum_val = 0
        for word in words_list:
            print(f'{word}: {words_dict[word]}')
            sum_val += words_dict[word]
        print(f'Grand Total: {sum_val}')
        break

    if word not in words_dict:
        words_dict[word] = 1
        words_list.append(word)
    else:
        words_dict[word] += 1