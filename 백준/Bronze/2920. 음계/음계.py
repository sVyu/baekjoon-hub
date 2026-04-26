num_list = list(map(int, input().split()))
num_list_copy = num_list.copy()

if(num_list_copy == sorted(num_list)): print("ascending")
elif(num_list_copy == sorted(num_list, reverse=True)): print("descending")
else: print("mixed")