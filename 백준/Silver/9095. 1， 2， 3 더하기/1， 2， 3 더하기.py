n = int(input())
num_list = [int(input()) for _ in range(n)]

number_of_cases_list = [0, 1, 2, 4]

for i in range(4, 11):
    number_of_cases_list.append(number_of_cases_list[i-1] + number_of_cases_list[i-2] + number_of_cases_list[i-3])

for i in num_list:
    print(number_of_cases_list[i])