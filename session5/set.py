event_1 = {101, 102, 103, 104, 105}
event_2 = {103, 104, 105, 106, 107}

common_students = event_1 & event_2
all_students = event_1 | event_2

print("Common students:", common_students)
print("All students:", all_students)