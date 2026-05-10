a = 31
t = type(a) # class <int>
print(t)

a = 31.25
t = type(a) # class <float>
print(t)

a = "Harry"
t = type(a) # class <str>
print(t)

a = "31"
t = type(a) # class <str>
print(t)

# You can change the type by using the follow code:
a = "31.12"
b = float(a) # a but the type should be float
t = type(a) # class <int>
print(t)
 
str(31) # =>"31" # integer to string conversion
int("32") # => 32 # string to integer conversion
float(32) # => 32.0 # integer to float conversion

# RULES FOR CHOOSING AN IDENTIFIER :
# variable name can contain alphabets, digits, and underscores.
# A variable name can only start with an alphabet and underscores.
# A variable name can’t start with a digit.
# No while space is allowed to be used inside a variable name.