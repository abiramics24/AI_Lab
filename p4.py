def vacuum_agent(location, rooms):
    while True:
        print("\nCurrent location:", location)

        if rooms[location] == "Dirty":
            print("Room", location, "is dirty. Cleaning...")
            rooms[location] = "Clean"
        else:
            print("Room", location, "is already clean.")

        print("Room status:", rooms)

        if all(status == "Clean" for status in rooms.values()):
            print("\nAll rooms are clean!")
            break

        if location == "A":
            location = "B"
        else:
            location = "A"


# Initial room conditions
rooms = {
    "A": input("Enter status of Room A (Dirty/Clean): "),
    "B": input("Enter status of Room B (Dirty/Clean): ")
}

location = input("Enter agent's starting location (A/B): ")

vacuum_agent(location, rooms)