def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    print("0 C =", celsius_to_fahrenheit(0), "F")
    print("32 F =", round(fahrenheit_to_celsius(32), 2), "C")
