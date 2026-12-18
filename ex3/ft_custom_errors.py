class GardenError(Exception):
    def __init__(self, message: str = "An unknown Garden error") -> None:
        self.message = message
        super().__init__(self.message)


def checkplant():
    raise PlantError("The Tomato plant is wilting\n")


def checkwater():
    raise WaterError("The garden is low on water\n")


class PlantError(GardenError):
    def __init__(self, message: str = "An unknown Plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "An unknown Water error") -> None:
        super().__init__(message)


def main():
    print("=== Checking Custom Garden Errors ===\n")
    print("Testing Plant Error...")
    try:
        checkplant()
    except PlantError as e:
        print(f"Plant Error: {e}")

    print("Testing Water Error...")
    try:
        checkwater()
    except WaterError as e:
        print(f"Water Error: {e}")

    print("Testing All Custom Errors...")
    for error in [PlantError, WaterError]:
        try:
            if error == PlantError:
                checkplant()
            elif error == WaterError:
                checkwater()
        except error as e:
            print(f"{error.__name__}: {e}")
    print("All Custom Errors Checked")


if __name__ == "__main__":
    main()
