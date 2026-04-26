num = int(input())
vote = list(input())

if vote.count('A') > (num/2):
    print("A")
elif vote.count('B') > (num/2):
    print("B")
else:
    print("Tie")