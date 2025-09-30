import random
print("--------------")
print("welcome to the number guessing game")
print("--------------")
n=6
random_number=random.randint(1, 100)
for i in range(1, n):
    guess=int(input("enter your guess"))
    if guess <= 100:
        if guess == random_number:
            print("correct")
            break
        elif guess > random_number:
            print("too high")
        elif guess < random_number:
            print("too low")
    else:
        print("not in range 100, please enter valid number")
        continue

print(f"the number was{random_number}")