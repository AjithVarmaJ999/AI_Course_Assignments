# Knowledge Base
places = {
    "Hyderabad": {
        "tourist": ["Charminar", "Golconda Fort", "Hussain Sagar", "Ramoji Film City"],
        "food": ["Paradise Biryani", "Shah Ghouse", "Cafe Bahar", "Bawarchi"]
    },

    "Delhi": {
        "tourist": ["Red Fort", "India Gate", "Qutub Minar", "Lotus Temple"],
        "food": ["Chandni Chowk", "Karim's", "Paranthe Wali Gali", "Jama Masjid Food Street"]
    }
}

# User Input
city = input("Enter city: ")
days = int(input("Enter number of days: "))

if city in places:

    print("\n1. Tourist Places")
    for place in places[city]["tourist"]:
        print("-", place)

    print("\n2. Food Places")
    for place in places[city]["food"]:
        print("-", place)

    print("\n3. Combined Tour Plan")

    for i in range(days):
        tourist = places[city]["tourist"][i % 4]
        food = places[city]["food"][i % 4]

        print("\nDay", i + 1)
        print("Tourist Place:", tourist)
        print("Food Place:", food)

else:
    print("City not available in knowledge base.")
