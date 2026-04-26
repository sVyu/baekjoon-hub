while True:
    num_input = input()
    if(num_input == '0'): break
    else:
        num_list = list(map(int, num_input))
        # print(num_list)

        palindrome_check = True
        for i in range(len(num_list) // 2):
            if(num_list[i] == num_list[len(num_list)-1-i]): continue
            else: palindrome_check = False
        
        if(palindrome_check): print("yes")
        else: print("no")
