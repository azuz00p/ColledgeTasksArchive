from math import *
from random import *
from statistics import *


# ///////////////////////////////////////////////////////////////////////////////////////
# 17.11
def welcome():
    print("Добро пожаловать!")
    print("Так, сколько там строчек надо?")
    print("А, три? Тогда достаточно.")

def greet(name):
    print(f"Привет, {name}!")

def square(number):
    print(number ** 2)

def rectangle_area(w, h):
    print(w * h)

def convert_minutes(minutes):
    print(f"{minutes // 60} ч {minutes % 60} мин" if minutes > 60 else f"{minutes} мин")

# ///////////////////////////////////////////////////////////////////////////////////////
# 19.11
def double(number):
    return number * 2

def average(a, b, c):
    return (a * b * c) / 3

def is_even(number):
    return True if number % 2 == 0 else False

def max_of_two(a, b):
    return a if a > b else b

def to_minutes(hours, minutes):
    print(f"{hours * 60 + minutes} мин")

# ///////////////////////////////////////////////////////////////////////////////////////
# 23.11
def power(x, y):
    print(pow(x, y))

def root(num):
    print(sqrt(num))

# ///////////////////////////////////////////////////////////////////////////////////////
# 24.11
def circle(r):
    print(f"Длинна окружности: {round(pi * r * 2, 2)}\nПлощадь круга: {round(pi * r ** 2, 2)}")

def paint(s):
    print(f"Нужно банок: {ceil(s / 2.5)}")

def distance(a, b):
    print(f"Расстояние: {int(fabs(a - b))}м")

# ///////////////////////////////////////////////////////////////////////////////////////
# 26.11
def dice():
    print(f"Выпало число: {randint(1, 6)}")

def coin():
    print(f"Судьба решила... {"Орёл" if random() >= 0.5 else "Решка"}")

# ///////////////////////////////////////////////////////////////////////////////////////
# 01.12
def road_time(lst=[]):
    for i in range(10):
        lst.append(int(input("Введите время пути: ")))
    print(f"Среднее время пути: {mean(lst)}\nМедиана: {median(lst)}")
    # Зависит от цели: если нужна конкретика, то лучше использовать среднее значение; если конкретика не нужна - можно обойтись медианой.

def sleep_time(time=[8.5, 4.0, 9.0, 5.5, 8.0, 3.5, 7.5, 9.5, 4.5, 8.0]):
    print("Хватает сна" if mean(time) >= 7 and mean(time) <= 9 else "Сна недостаточно", f"Дисперсия сна: {variance(time)}", sep="\n")
