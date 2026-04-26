import sys
input = sys.stdin.readline

book_dict = {}
for _ in range(int(input())):
    book_name = input().rstrip()
    if book_name in book_dict: book_dict[book_name] += 1
    else: book_dict[book_name] = 1

print(sorted(book_dict.items(), key=lambda x:(-x[1], x[0]))[0][0])