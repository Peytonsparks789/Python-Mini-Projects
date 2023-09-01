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


# Write a function to append data to the travel_log list
# student_grades[student] = "Exceeds Expectations"
def add_new_country(country, visits, cities):
    new_country = {
            "country": country,
            "cities_visited": cities,
            "total_visits": visits
        }
    travel_log.append(new_country)


add_new_country("Russia", 2, ["Moscow", "Saint Petersburg"])


for country in travel_log:
    for item in country:
        print(f"{item}: {country[item]}")

