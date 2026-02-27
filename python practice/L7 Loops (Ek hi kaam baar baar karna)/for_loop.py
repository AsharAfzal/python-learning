# Loop in Python
# Loop is a programming structure that allows you to repeat a block of code multiple times. In Python, there are two main types of loops: for loops and while loops.
#loop use krne k lye list jese friend_list = ["ali", "ahmed", "sara", "fatima", "khaled"] k bad (for) keyword use krna hota hai or for k bad variable name (friend) use krna hota hai or us k bad (in) keyword use krna hota hai or us k bad list ka name (friend_list) use krna hota hai or us k bad colon (:) use krna hota hai or us k bad indentation use krna hota hai or us k bad print statement use krna hota hai jese print("Assalam o alikum...! " + friend)


friend_list = ["ali", "ahmed", "sara", "fatima", "khaled"]

for friend in friend_list:
    print("Assalam o alikum...! " + friend)
# Output:
#Assalam o alikum...! ali
#Assalam o alikum...! ahmed
#Assalam o alikum...! sara
#Assalam o alikum...! fatima
#Assalam o alikum...! khaled


# Ye 0 se 4 tak ginti print karega (total 5 bar)
for i in range(5):
    print("Count is:", i)