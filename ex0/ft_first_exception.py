def input_temperature(temp):
    print(f"Input given is: {temp}")
    return int(temp)


def test_temperature():
    try:
        print(f"Temperature is now: '{input_temperature('25')}°C'\n")
        input_temperature("abc")
    except Exception as e:
        print(f"Input Error: {e}\n")


def main():
    print("=== Temperature Input Test ===\n")
    test_temperature()
    print("=== Program did not Crash ===")
    print("=== End of Test ===")


if __name__ == "__main__":
    main()
