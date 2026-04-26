num_input = int(input())
fibonacci_list = [0, 1]
for i in range(2, num_input + 1):
    fibonacci_list.append((fibonacci_list[i-1] + fibonacci_list[i-2]))

print(fibonacci_list[num_input])