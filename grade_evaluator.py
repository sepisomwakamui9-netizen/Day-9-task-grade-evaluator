# grade_evaluator.py

# Ask for user input
name = input("Enter student name: ")
score = int(input("Enter score (0-100): "))

# Determine grade using if-elif-else
if 90 <= score <= 100:
    grade = "A"
elif 80 <= score <= 89:
    grade = "B"
elif 70 <= score <= 79:
    grade = "C"
elif 60 <= score <= 69:
    grade = "D"
elif 0 <= score < 60:
    grade = "F"
else:
    grade = "Invalid score!"  # handles scores outside 0–100

# Print result
print("\n--- Grade Evaluation ---")
print(f"Student: {name}")
print(f"Score: {score}")
print(f"Grade: {grade}")
