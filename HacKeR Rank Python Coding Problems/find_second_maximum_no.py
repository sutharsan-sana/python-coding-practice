#used solution in hacker_rank
# sorted_list = sorted(list)
# print(sorted_list[-2])


num = [1,3,2,4,6,8,77,2,4,2,76,82.2, 28,21,100,999,1000]


def find_max_():
    max = num[0]
    for i in num:
        if  i > max:
            max = i
            
    return max
print("fist_maximum_number:",find_max_())
    
  
def find_sec_max():
    second_max = 0  
    max_value = find_max_()
    for i in num:
        if i < max_value and i > second_max:
            second_max = i
            
    return second_max

print("second_maximum_number:",find_sec_max())



        
         