"""
You are going to write a program that calculates the average student height from a List of heights.

e.g. student_heights = [180, 124, 165, 173, 189, 169, 146]

The average height can be calculated by adding all the heights together and dividing by the total number of heights.

Important You should not use the sum() or len() functions in your answer. You should try to replicate their functionality using what you have learnt about for loops.
"""
total, count = 0, 0
student_heights = input("Provide a list of student heights: ").split(', ')
for student in student_heights:
    total += int(student)
    count += 1
avg = total // count
print(avg)

student_heights = [123, 157, 136, 190, 158, 132, 152]
