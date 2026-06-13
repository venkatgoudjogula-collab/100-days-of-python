print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill=5
        print("Child tickets are $5.")
    elif age <= 18:
        bill=7
        print("Youth tickets are $7.")
    else:
        bill=12
        print("Adult tickets are $12.")

    want_photo=input("Do You want to have photo take?Type y for Yes or n for No")
    if want_photo=="y":
        #add $3 to bill
        bill+=3
    print(f"Your Final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
