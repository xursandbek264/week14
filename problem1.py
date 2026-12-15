stamps = ["Turkey", "UAE", "Turkey", "Japan", "Kazakhstan", "UAE", "Turkey"]
countries=set(stamps)
print(f"Total stamps: {len(stamps)}")
print(f"Different countries: {len(countries)}")
print(f"Countries: {(" , ").join(sorted(countries))}")
trip=input("Next trip: ")
if trip in countries:
    print(f"Sardor has already visited {trip}")
else:
    countries.add(trip)
    print(f"New country! Added {trip}.")
print(f"Different countries now: {len(countries)}")
