def water_plant(plant_name):
    if plant_name == plant_name.capitalize():
        print(f"Watering the {plant_name}...[Done]")
    else:
        raise ValueError(f"Plant name is not capitalized: {plant_name}")


def test_watering_plant():
    print("=== Testing Watering Plant Function ===\n")
    print("Opening the watering system...\n")
    plants = [
        ["Tomato", "Lettuce", "Carrot", "Spinach"],
        ["Basil", "Parsley", "oregano", "Rosemary"],
    ]
    try:
        print("Watering the valid batch of plants...\n")
        for plant in plants[0]:
            water_plant(plant)
        print("\nWatering the invalid batch of plants...\n")
        for plant in plants[1]:
            water_plant(plant)
    except Exception as e:
        print(f"Error occurred: {e}\nEnding tests early due to the error.\n")
    finally:
        print("Initiating the cleanup process...\n")
        print("Finished testing watering plants.\n")
    print("Cleanup process completed. All resources released.")


if __name__ == "__main__":
    test_watering_plant()
