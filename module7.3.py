airport_data = {
    "KJFK": "John F. Kennedy International Airport (USA)",
    "KLAX": "Los Angeles International Airport (USA)",
    "EGLL": "London Heathrow Airport (UK)",
    "LFPG": "Paris Charles de Gaulle Airport (France)",
    "EDDF": "Frankfurt Airport (Germany)",
}

user_input = input("Enter\nN for new airport\nE for existing airport\nD for airport data\nQ for quit:  ").upper()

while user_input != "Q":
    if user_input == "N":
        user_icao = input("Enter ICAO code: ").upper()
        user_airport = input("Enter airport name: ")
        airport_data[user_icao] = user_airport
    elif user_input == "E":
        user_request_icao = input("Enter ICAO code: ").upper()
        print(airport_data[user_request_icao])
    elif user_input == "D":
        print(airport_data)

    user_input = input("Enter\nN for new airport\nE for existing airport\nD for airport data\nQ for quit:  ").upper()

print("The program is quitting. Bye!")
