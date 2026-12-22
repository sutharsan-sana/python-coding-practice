n = int(input("Enter the number of students: "))
student_marks = {}

for _ in range(n):
    name, *line = input("Enter student name and scores (e.g., 'Harry 37.21 37.21'): ").split()
    scores = list(map(float, line))
    student_marks[name] = scores
    
query_name = input("Enter the name of the student to query: ")

f_output = [ f"{sum(marks)/len(marks):.2f}" for names, marks in student_marks.items() if names == query_name]
print(f_output[0])
print(student_marks)



