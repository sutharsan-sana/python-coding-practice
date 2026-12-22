

result = []
for _ in range(int(input("enter  the range:"))):
    name = input("enter the name:")
    score = float(input("enter the score"))
    result.append([name,score])
    

second_lowest_mark = sorted(set(student[1] for student in result))[1]

output_names = sorted(names[0] for names in result if second_lowest_mark == names[1])

for i in output_names:
    print(i)
    
    
    


	
	
	
	





	

	
	
	






    
    

    
