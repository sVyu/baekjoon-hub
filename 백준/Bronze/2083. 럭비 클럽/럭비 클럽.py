import sys
input = sys.stdin.readline

while True:
    name, age, weights = map(str, input().split())
    if name == '#': break
    else:
        age, weights = int(age), int(weights)
        if age > 17 or weights >= 80:
            ones_class = 'Senior'
        else:
            ones_class = 'Junior'
        
        print(name, ones_class)