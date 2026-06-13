try:
    age = int(input("How old are you?"))
except ValueError:
    print("You have type a invalid input.Please try again with a valid age.")
    age = int(input("How old are you?"))
if age > 18:
    print(f"You can drive at age {age}.")

