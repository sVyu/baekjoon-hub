num = int(input())
num_list = [list(map(int, input().split())) for _ in range(num)]
meeting_end_time = 0
count = 0
num_list.sort(key=lambda x: (x[1], x[0]))

for i in range(len(num_list)):
    if(num_list[i][0] >= meeting_end_time):
        meeting_end_time = num_list[i][1]
        count += 1

print(count)