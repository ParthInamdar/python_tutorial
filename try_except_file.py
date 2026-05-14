try:
    with open("output.txt", "w") as file:
        print("hello world")
except FileNotFoundError:
    print("file not found")
