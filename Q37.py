numbers = [10, 40, 20, 50, 30]
unique = sorted(set(numbers))
if len(unique) >= 2:
    print("Second largest =", unique[-2])
else:
    print("Second largest value does not exist.")
