numbers = [10, 20, 30, 40]
value = int(input("Enter element to find: "))
if value in numbers:
    print("Index =", numbers.index(value))
else:
    print("Element not found.")
