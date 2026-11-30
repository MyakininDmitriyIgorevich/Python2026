def factorial(number):
    """Аргумент — целое число от 0 до 20."""
    if number == 0:
        return 1
    return number * factorial(number - 1)

def factorial_iter(number):
    """Итеративный факториал. Аргумент — целое число >= 0."""
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result