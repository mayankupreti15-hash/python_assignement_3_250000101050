numbers = [10, 20, 30, 40]
position = int(input("Enter index to remove: "))
if position >= 0 and position < len(numbers):
    removed = numbers.pop(position)
    print("Removed =", removed)
print(numbers)
