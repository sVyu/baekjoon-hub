N = int(input())
are_they_cheese = list(input().split())
# print(are_they_cheese)

cheese_set = set()
for atc in are_they_cheese:
    if len(atc) >= 6 and str(atc[-6:]) == 'Cheese':
        cheese_set.add(atc)
# print(cheese_set)

print("yummy" if len(cheese_set) >= 4 else "sad")