def input_temperature(temp):
    print(f"Input given is: {temp}")
    t_temp = int(temp)
    if t_temp < 0:
        raise ValueError("Temperature is too cold for plants!(min 0°C)")
    elif t_temp > 40:
        raise ValueError("Temperature is too hot for plants!(max 40°C)")
    else:
        print(f"Temperature is within acceptable range: {t_temp}°C")
    return t_temp


def test_temperature():
    try:
        print(f"Temperature is now: '{input_temperature('25')}'\n")
        input_temperature("abc")
        input_temperature("100")
        input_temperature("-50")
    except Exception as e:
        print(f"Input Error: {e}\n")


def main():
    print("=== Temperature Input Test ===\n")
    test_temperature()
    print("=== Program did not Crash ===")
    print("=== End of Test ===")


if __name__ == "__main__":
    main()
