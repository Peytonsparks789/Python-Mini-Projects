"""
You are going to write a program that calculates the highest score from a List of scores.

e.g. student_scores = [78, 65, 89, 86, 55, 91, 64, 89]

Important you are not allowed to use the max or min functions. The output words must match the example. i.e
"""

scores = input("Enter a lsit of student scores: ").split()

high_score = 0

# Ensure scores are all of type int so I do not need to continuously cast datatypes
for score in range(len(scores)):
    scores[score] = int(scores[score])

for score in scores:
    if score > high_score:
        high_score = score

print(f"The high score is {high_score}.")