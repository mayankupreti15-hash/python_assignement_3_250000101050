numbers = [10, 20, 30, 20]
value = int(input("Enter value to remove: "))
if value in numbers:
    numbers.remove(value)
print(numbers)
