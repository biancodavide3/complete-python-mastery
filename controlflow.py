#!/home/david/anaconda3/envs/mosh/bin/python3

# comparison operators can be applied to both numbers and strings

print(10 > 20) 
print("apple" < "banana")

# if statements

temperature = 15
if temperature < 10:
    print("It's cold!")
elif 10 <= temperature <= 25: # can chain operators to easily test numeric intervals
    print("Mild weather!")
else:
    print("It's hot!")

# ternary operator

age = 22
message = "Eligible" if age >= 18 else "Not Eligible"
print(message)

# logical operators

high_income = True
good_credit = False
is_student = False

if high_income and good_credit and not is_student:  # can chain logical operators
    print("Eligible")

# for loops

for num in range(0, 11, 2): # start index included, end index excluded, step size
    print(f"num = {num} ; square = {num**2}")

for _ in range(3):  # convention to use _ when you dont need the variable
    print("Hello World!")

# exiting early

successful = True
for _ in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break

sucessful = False
for _ in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else: # executed if we dont' exit with break
    print("Attempted 3 times and failed") 

# it is advised to use structured programming in these cases anyways

# nesting loops
for x in range(5):
    for y in range(3):
        print(f"({x}, {y})")

# iterable

# range object is of type range which is iterable therefore it can be used in for loop
print(type(range(2))) 

for character in "Apple":   # str is iterable
    print(character)

for element in [1, "Banana"]:    # list is iterable
    print(element)

# for item in shoppping_cart:   # even a custom object can be made iterable
#   print(item)

# while loop

command = ""
while command != "quit":
    command = input(">")
    print("ECHO", command)

# infinite loop (use with caution)

while True:
    command = input(">")
    print("ECHO", command)
    if command.lower() == "quit":
        break





