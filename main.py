# Лабораторная работа #4 — функциональное программирование

print("Задание 1")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

print("Задание 2")
from functools import reduce

n = 5
factorial = reduce(lambda x, y: x * y, range(1, n + 1))
print(factorial)

print("Задание 3")


def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@log_decorator
def greet(name):
    return f"Привет, {name}!"


print(greet("Анна"))
