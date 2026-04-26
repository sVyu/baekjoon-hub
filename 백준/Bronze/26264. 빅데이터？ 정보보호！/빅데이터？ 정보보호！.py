from collections import defaultdict

N = int(input())
s = list(input())
len_s = len(s)

idx = 0
interest = defaultdict(int)

while idx < len_s:
    if s[idx] == 's':
        interest['security'] += 1
        idx += 8
    else:
        interest['bigdata'] += 1
        idx += 7

if interest['security'] > interest['bigdata']: print("security!")
elif interest['security'] < interest['bigdata']: print("bigdata?")
else: print("bigdata? security!")