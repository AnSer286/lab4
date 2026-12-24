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

print("Задание 4")
import time


def memoize(func):
    cache = {}

    def wrapper(*args):
        start_time = time.time()
        if args not in cache:
            cache[args] = func(*args)
        end_time = time.time()
        print(f"Время выполнения {func.__name__}: {end_time - start_time:.3f} сек")
        return cache[args]

    return wrapper


@memoize
def slow_function(x):
    time.sleep(1)
    return x * x


print(slow_function(5))
print(slow_function(5))

print("Задание 5")


def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(times=3)
def say_hello():
    print("Привет!")


say_hello()