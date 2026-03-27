#!/home/david/anaconda3/envs/mosh/bin/python3

# this is all built in python without any modules imported

hello = "Hello World"
print(hello)
print(hello[0:3])  # string slicing
print(hello[:3])
print(hello[-1])
print(hello[6:])

formatted = f"{hello}!"  # formatted strings like js
print(formatted)

something = "    something  "
print(something.strip())  # strip left empty space
print(something.rstrip()) # strip right empty space
print(something.title())  # first char is upper
print(something) # original variable does not chance, it's immutable
print(something.find("ome")) # find index of "ome" in string -> 5 
print(something.replace("some", "no")) # replaces all occurrences!
print("h" in something)

x = 1
# x = 1.1     # floating point
# x = 1 + 2j  # complex numbers
y = 2
print(x / y)  # division -> 0
print(x // y) # integer divion -> 0 
y **= 3         # augmented operator -> 8
print(y)
print(round(2.9))
print(abs(-2.2))
# additional functions found in math module

x = int(input("x: ")) # cast result of input which is str to int
print(type(x)) 
print(x + 1)          # and then sum

# Falsy values -> when casted to bool they return False, everything else is True
print(bool(""))
print(bool(None))
print(bool(0))





