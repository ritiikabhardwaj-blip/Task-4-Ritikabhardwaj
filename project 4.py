# General Knowledge Quiz

score = 0

# Question 1
answer = input("1. What is the capital of France? ").strip().lower()

if answer == "paris":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Paris.")

# Question 2
answer = input("2. Which planet is known as the Red Planet? ").strip().lower()

if answer == "mars":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Mars.")

# Question 3
answer = input("3. Who wrote the play 'Romeo and Juliet'? ").strip().lower()

if answer == "william shakespeare":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is William Shakespeare.")

# Final Score
print("\nQuiz Completed!")
print(f"Your final score is {score}/3")