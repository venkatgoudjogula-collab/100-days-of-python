# Functions with input
#
# def greet_with_name(name,location):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
#
# greet_with_name("Jack Bauer")

#function with more than 1 input
def greet_with(name,location):
    print(f"Hello {name}")
    print(f"Did you know {location}?")
greet_with("Venkat","Hyderabad")

def my_function(a,b):
    print(a)
    print(b)
    print(a+b)
my_function(2,5)
my_function(a=3,b=5)#keyword argument
