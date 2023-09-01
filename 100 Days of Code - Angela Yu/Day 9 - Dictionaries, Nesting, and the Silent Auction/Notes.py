"""
    Basic Dictionaries
"""
def basic_dictionaries():
    programming_dictionary = {
        "Bug": "A error in a program that prevents the program from running as expected",
        "Function": "A piece of code that can be called to increase modularity",
    }
    print(programming_dictionary["Bug"])

    # Clear a dict by redeclaring empty dict
    empty_dict = {}

    # Change a dict value
    programming_dictionary["Bug"] = "A moth in a computer"

    # Create new entry or edit existing entry
    print(programming_dictionary["Bug"])

    # Loop through a dict
    for key in programming_dictionary:
        print(key)
        print(programming_dictionary[key])


"""
    Nested Dictionaries
"""
def nested_dictionaries():
    nested_dict = {
        "key": ["apples", "bananas"],
        "key2": {
            "key3": 43
        }
    }

    # List in a dict
    travel_log = {
        "France": ["Paris", "Lille", "Dijon"]
    }
    for country in travel_log:
        for city in travel_log[country]:
            print(f"{country}: {city}")

    # List in a nested dict
    travel_log = {
        "France": {"cities_visited": ["Paris", "Lille", "Dijon"]}
    }
    for country in travel_log:
        for cities in travel_log[country]:
            for city in travel_log[country][cities]:
                print(f"{country}: {city}")

    # Dict in a dict
    cities_visited = {
        "France": {
            "Paris": 12,
            "Lille": 5,
            "Dijon": 1
        }
    }
    for country in cities_visited:
        for city in cities_visited[country]:
            print(f"{country}: {city} | {cities_visited[country][city]}")


    # Dict in a list
    travel_log = [
        {
            "country": "France",
         "cities_visited": ["Paris", "Lille", "Dijon"],
         "total_visits": 12
        },
        {
            "country": "Germany",
            "cities_visited": ["Berlin", "Hamburg", "Stuttpart"],
            "total_visits": 5
        }
    ]



nested_dictionaries()