num = int(input())

# 10의 자리, 1의 자리
tens_place, ones_place = num // 10, num % 10
# print(tens_place, ones_place)

# 새로 만든 숫자 : -1로 초기화
new_number = -1 # new_number = 0
count = 0
while num != new_number:
    new_number = (ones_place * 10) + (tens_place + ones_place) % 10
    count += 1
    tens_place, ones_place = new_number // 10, new_number % 10
    # print(new_number, count)

print(count)