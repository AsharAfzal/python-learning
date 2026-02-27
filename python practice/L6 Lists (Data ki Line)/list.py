# This code demonstrates the use of a list in Python to store and access names.
# A list is a collection of items that are ordered and changeable. In this example, we create a list called 'list__name__' that contains several names. We then print the entire list and access specific elements using their index.
# Note: In Python, list indices start at 0, so the first element is accessed with index 0, the second with index 1, and so on.
# The output of this code will show the entire list of names, followed by the first and fourth names in the list.
# Output:
# ['Ashar', 'Ali', 'Hassan', 'Hussain', 'Zainab']

list__name__ = ["Ashar", "Ali", "Hassan", "Hussain", "Zainab"]
print(list__name__)
print(list__name__[0])  # Accessing the first element Ashar
print(list__name__[3])  # Accessing the fourth element Hussain

# Additional List Operations:

# 1. Negative Indexing - Access elements from the end
print("\n--- Negative Indexing ---")
print("Last element:", list__name__[-1])  # Zainab
print("Second to last:", list__name__[-2])  # Hussain

# 2. Slicing - Get a portion of the list
print("\n--- Slicing ---")
print("First three elements:", list__name__[0:3])  # ['Ashar', 'Ali', 'Hassan']
print("From index 2 to end:", list__name__[2:])  # ['Hassan', 'Hussain', 'Zainab']

# 3. List Length
print("\n--- List Length ---")
print("Length of list:", len(list__name__))  # 5

# 4. Adding Elements
print("\n--- Adding Elements ---")
list__name__.append("Aisha")  # Add to end
print("After append:", list__name__)
list__name__.insert(1, "Fatima")  # Insert at index 1
print("After insert:", list__name__)

# 5. Removing Elements
print("\n--- Removing Elements ---")
list__name__.remove("Ali")  # Remove by value
print("After remove:", list__name__)
list__name__.pop()  # Remove last element
print("After pop:", list__name__)

# 6. Sorting
print("\n--- Sorting ---")
list__name__.sort()
print("Sorted list:", list__name__)
list__name__.reverse()
print("Reversed list:", list__name__)

# 7. List Comprehension
print("\n--- List Comprehension ---")
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print("Squared numbers:", squared)

# 8. Checking if item exists
print("\n--- Membership Test ---")
print("'Ashar' in list__name__:", "Ashar" in list__name__)
print("'John' in list__name__:", "John" in list__name__)
