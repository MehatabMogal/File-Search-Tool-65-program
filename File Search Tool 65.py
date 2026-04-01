text = input("Enter text to search: ")

with open("data.txt", "r") as file:
    content = file.read()

if text in content:
    print("Found!")
else:
    print("Not Found!")