def input_temperature(temp=None):
    print(f"Input given is: {temp}")
    try:
        temperature = int(temp)
    except ValueError:
        print(f"Input Error. Invalid literal for int() with base 10: {temp}\n")
        return
    return temperature


def test_temperature():
    try:
        print(f"Temperature is now: '{input_temperature('25')}'\n")
        input_temperature("abc")
    except Exception as e:
        print(f"An error occurred: {e}\n")


def main():
    print("=== Temperature Input Test ===\n")
    test_temperature()
    print("=== Program did not Crash ===")
    print("=== End of Test ===")


if __name__ == "__main__":
    main()
