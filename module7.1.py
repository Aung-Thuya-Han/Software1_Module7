seasons = ("Spring", "Summer", "Autumn", "Winter")
spring = [3, 4, 5]
summer = [6, 7, 8]
autumn = [9, 10, 11]
winter = [12, 1, 2]

user_number = int(input("Enter a number of a month: "))

while user_number in range(1, 13):
    if user_number in spring:
        print(seasons[0])
    elif user_number in summer:
        print(seasons[1])
    elif user_number in autumn:
        print(seasons[2])
    else:
        print(seasons[3])
    user_number = int(input("Enter a number of a month: "))

