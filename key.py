d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

try:
    key = int(input("Enter a key: "))

    if key in d:
        print(f"The value for key {key} is: {d[key]}")
    else:
        print(f"Key {key} not found in the dictionary.")

except ValueError:
    print("Please enter a valid integer.")