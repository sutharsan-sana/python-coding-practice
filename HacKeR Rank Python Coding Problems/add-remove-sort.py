attendees = ["Maria", "John", "Sam", "Kumar", "Sam", "Sara"]
new_name = "Max"
cancelled_name = "Sam"

attendees.append(new_name)
attendees = [name for name in attendees if name != cancelled_name]
attendees.sort()
print(attendees)



