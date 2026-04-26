num_of_com = int(input())
num_of_pair = int(input())
pair_list = [list(map(int, input().split())) for _ in range(num_of_pair)]
# print(pair_list)

graph = [[] for _ in range(num_of_com + 1)]
# print(graph)

for i in range(len(pair_list)):
    graph[pair_list[i][0]].append(pair_list[i][1])
    graph[pair_list[i][1]].append(pair_list[i][0])
# print(graph)

check_list = [False] * (num_of_com+1)
def check_infected(n) :
    if(check_list[n] == False):
        check_list[n] = True
        for i in graph[n]:
            check_infected(i)
            # print(i)

check_infected(1)
# print(check_list)
print(check_list.count(True)-1)