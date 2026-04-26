num = int(input())

word_dict = {}
for i in range(num):
    word = input()
    word_dict[word] = len(word)

# word_dict = sorted(word_dict.items(), key=lambda x:(x[1], x[0]))
# print(word_dict)

# 1. 길이순(x[1]), 2.(같은 길이인 경우)사전순(x[0])
for i in sorted(word_dict.items(), key=lambda x:(x[1], x[0])):
    print(i[0])