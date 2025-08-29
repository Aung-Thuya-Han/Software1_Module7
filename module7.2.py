names = set()
user_name = input("Enter a name: ")

while user_name != "":
    if user_name not in names:
        names.add(user_name)
        print("New name!")
    else:
        print("Existing name...")
    user_name = input("Enter a name: ")

for name in names:
    print(name)
