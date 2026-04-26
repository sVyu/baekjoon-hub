N = int(input())
colors = list(input())
dict_c = dict({'B' : 0, 'R' : 0})
dict_c[colors[0]] += 1

for i in range(1, N):
    if colors[i-1] != colors[i]:
        dict_c[colors[i]] += 1

print(min(dict_c.values())+1)