def garden_operations(operation_number):
    if operation_number == 0:
        int('abc')
    elif operation_number == 1:
        10 / 0
    elif operation_number == 2:
        open("non_existent_file.txt")
    elif operation_number == 3:
        123 + "hello"
    else:
        return


def test_error_types():
    print("===Garden Operations Error Testing===")
    for i in range(0, 5):
        print(f"Testing Operation {i}:")
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}\n")
        except (FileNotFoundError, TypeError) as e:
            print(f"Error: {e}\n")
    print("\n===Operations completed===")
    print("All error types have been tested.")


if __name__ == "__main__":
    test_error_types()
