# Baseline self-assessment: Python, logic and data literacy
# Answer honestly. This is a self-check, not a graded or externally verified test.

questions = [
    ("Python", "What is the output of print(3 + 2 * 4)?", "11"),
    ("Python", "Which Python type is commonly used for whole numbers?", "int"),
    ("Python", "Which keyword is used to make a decision?", "if"),
    ("Logic", "What comes next: 2, 4, 6, 8, ...?", "10"),
    ("Logic", "If all roses are flowers, are roses flowers? (yes/no)", "yes"),
    ("Data literacy", "What is the average of 2, 4 and 6?", "4"),
    ("Data literacy", "Which is larger: 0.7 or 0.65?", "0.7"),
]

scores = {"Python": 0, "Logic": 0, "Data literacy": 0}

print("BASELINE SELF-ASSESSMENT")
print("Enter your answers. Answers are checked without case sensitivity.\n")

for area, question, expected in questions:
    print(question)
    answer = input("Your answer: ").strip()
    if answer.lower() == expected.lower():
        scores[area] += 1
        print("Correct!\n")
    else:
        print(f"Not quite. Suggested answer: {expected}\n")

print("RESULTS")
for area, score in scores.items():
    total = sum(1 for item in questions if item[0] == area)
    print(f"{area}: {score}/{total}")

print(f"Total: {sum(scores.values())}/{len(questions)}")
print("\nCopy your actual scores into learning_report.md.")
