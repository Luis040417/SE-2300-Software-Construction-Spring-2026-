import json
from city import City
from CelestialObject import CelestialObject

def printOptions():        # print out the options for the user to pick a city.
    counter = 0
    print("Enter a city that is closest to you: ")
    for i in city_objects:     # Loop through the cities and print them out alongside an index.
        print(f'{counter}: {i.name}')
        counter += 1
def printMonths():          # Print out the months for the user to select.
    while True:
        try:
            userMonth = int(input("Select a month (1-12): "))

            if 1 <= userMonth <= 12:        # Validate user input.
                return userMonth
            else:
                print("Invalid input. Please enter a number between 1 and 12.")

        except ValueError:
            print("Invalid input. Please enter a number 1-12.")
def cityInput(input):       # Returns a city object based on user input.
    input = int(input)
    counter = 0

    for i in city_objects:
        if counter == input:
            return i #.name
        counter += 1
def generateList(city, month, hemisphere):  # Generates the final viewing list for the user.
    print(f'\nViewing list for {city}:')
    for i in celestial_objects:
        if i.isVisible(month, hemisphere):
            i.printInfo()

# open and read json files containing cities and celestial objects.
with open("CelestialObjects.json") as f:
    CelObj_data = json.load(f)
with open("Cities.json") as f:
    cities_data = json.load(f)

# instantiate celestial objects.
celestial_objects = []
celestial_objects = [CelestialObject(**item) for item in CelObj_data]
# instantiate city objects.
city_objects = []
city_objects = [City(**item) for item in cities_data]

printOptions()
# Get city input from user, and validate the input.
while True:
    try:
        userCity = int(input(""))
        if 0 <= userCity < len(city_objects):
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")

# create city object from user input.
userCity = cityInput(userCity)
userMonth = printMonths()     # get month from user.

# generate the list of things to see.
generateList(userCity.name,userMonth,userCity.hemisphere)













