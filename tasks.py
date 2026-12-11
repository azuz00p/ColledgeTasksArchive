from functions import *
from big_tasks.readers_diary import diary as task_1
from random import *
from statistics import *
from datetime import *
from tkinter import *
import subprocess as otkryvashka

# Шаблон для расширения
"""
class T0000():
    def task1():
        print()

    def task2():
        print()

    def task3():
        print()
""" 

class T2409():
    def task1(name):
        print(f"Привет, {name}! Я - нейросеть ARIA.", f"Инициализация диалога с пользователем {name} завершена.", sep="\n")

    def task2(num1, num2, num3, num4):
        print(f"{num1}.{num2}.{num3}.{num4}", f"{num1}.{num2}.{num3}.{num4}:8080", sep="\n")

    def task3():
        print(*[" [O_O]", "/|___|\\", " |   |", "_|   |_", "RoboHelper v1.0"], sep="\n")

class T2509():
    def task1(num1, num2):
        print(num1 + num2, num1 * num2, sep="\n")

    def task2(num1=1, num2=2):
        print(f"{num1 // num2}\n{num1 % num2}")

    def task3(x, y, n):
        print(f"{n} пирожков будет стоить {x * n + (y * n) // 100} рублей и {y * n % 100} копеек")

    def task4(num):
        print(num // 100 + num % 100 // 10 + num % 10)

    def task5(num):
        print(f"{"Положительное" if num > 0 else "Ноль"}" if num >= 0 else "Отрицательное")

class T2909():
    def task1(num):
        print(f"{"Положительное" if num > 0 else "Ноль"}" if num >= 0 else "Отрицательное", "чётное" if num % 2 == 0 else "нечётное", sep=", ")

    def task2(cost, card):
        print(f"К оплате: {cost * (float(f"{0.9 if cost >= 10000 else 0.95}") if cost >= 5000 else 0) - (0.03 if card.lower() == "да" else 0)}")

class T0210():
    def task1(weather, temp):
        print("Остаёмся дома" if weather.lower() == "дождь" else f"{"Можно идти на пляж" if weather.lower() == "солнце" and temp > 25 else f"{"Идём гулять в парк" if weather.lower() == "солнце" and temp >= 15 else "Читаем книгу дома"}"}")

class T0510():
    def task1(name="user", subscription=True, code=False, VIP=True):
        print("Просмотр разрешён" if name == "user" and (subscription == True or code == True) and VIP else "Нужно оплатить")

    def task2(steps, workout_length, eco_mode):
        print("Поздравить" if (steps >= 10000 or workout_length > 45) and not eco_mode else "Не включать анимацию")

    def task3(n):
        print("*" * n for i in range(n))

    def task4(n):   
        print(*[f'{f"{i + 1}, " if i + 1 < n else i}' if i % 2 != 0 else "" for i in range(n)][:-2], sep="", end=f"{n if n % 2 == 0 else n - 1}\n")

class T1210():
    def task1(n):
        while n >= 0:
            print(n)
            n -= 1

class T1610():
    def task1(n):
        while True:
            if n == 0:
                break
            print(n)
            n = int(input())

    def task2():
        while True:
            n = input("Введите положительное число: ")
            try:
                if int(n) > 0:
                    break      
            except:
                print("Ошибка: Введено не число")

    def task3(n):
        list = []
        for i in range(n, 1, -5):
            if i % 2 == 0:
                continue
            list.append(i)
            if i < 10:
                print(f"Меньше 10\nВыбранные числа: {list[0]}", *list[1:], sep="; ")
                break

class T1910():
    def task1(line, word):
        print(line.find(word) if word in line else "Не найдено")

    def task2(phrase):
        print(phrase.replace(" ", "_"))

    def task3(line, symbol):
        print(f"Первое: {line.find(symbol)}, последнее: {line.rfind(symbol)}." if symbol in line else "Не найдено")

class T2110():
    def task1(n, line):
        print(line.upper() if n == "1" else ("Принято" if line.lower() == "да" else "Отклонено") if n == "2" else line.capitalize() if n == "3" else line.swapcase() if n == "4" else line.strip() if n == "5" else line.lstrip() if n == "6" else line.rstrip() if n == "7" else "Некорректное число")

class T2310():
    def task1(n):
        print([4] * n)

class T2710():
    def task1(s=" ", line="яблоко киви груша банан"):
        print("В списке есть бананы" if "банан" in line.lower().split(s.lower()) else "В списке нет бананов")

    def task2(s=" ", line="футболка книга мяч бутылка ключи телефон"):
        print("В рюкзаке лежит телефон" if "телефон" in line.lower().split(s.lower()) else "Проверить, взяли ли мы телефон")

    def task3(s=" ", line="-10 20 -21 30 1 -2 9 -5 13 32"):
        has_anomaly = False
        for temp in line.split(s.lower()):
            if int(temp) < 10 or int(temp) > 35:
                has_anomaly = True
                break
        print("Обнаружена аномалия" if has_anomaly else "Температура в норме")

class T2810():
    def task1(n, list=[]):
        for i in range(n):
            list.append(int(input()))
        max_elem = list[0]
        for num in list:
            max_elem = max(max_elem, num)
        print(max_elem)

    def task2(n, list=[]):
        for i in range(n):
            list.append(int(input()))
        min_elem = list[0]
        for num in list:
            min_elem = min(min_elem, num)
        print(*list + "\n" + min_elem)

class T3010():
    def task1(n, list=[]):
        for i in range(n):
            list.append(int(input()))
        print(*list + "\n" + max(list))

class T0211():
    def task1(s=" ", line="5 7 3 11 27 -36 40 -5 -3 8"):
        print(max(line.split(s)), min(line.split(s)))

class T0611():
    def task1(s=" ", line="5 7 3 11 27 -36 40 -5 -3 8"):
        line = line.split(s)
        for i in range(len(line) - 1):
            for j in range(len(line) - 1 - i):
                line[j],line[j + 1] = line[j + 1] if line[j] > line[j + 1] else line[j], line[j] if line[j] > line[j + 1] else line[j + 1]
        print(line)

    def task2(s=" ", line="5 7 3 11 27 -36 40 -5 -3 8"):
        line = line.split(s)
        for i in range(len(line) - 1):
            min_value, min_index = min(line[i:]), line.index(min(line[i:]), i)
            line[i], line[min_index] = line[min_index], line[i]
        print(line)

    def task3(list=[]):
        for i in range(10):
            list.append(int(input()))
        for i in range(len(list) - 1):
            for j in range(len(list) - 1 - i):
                list[j],list[j + 1] = list[j + 1] if list[j] > list[j + 1] else list[j], list[j] if list[j] > list[j + 1] else list[j + 1]
        print(list)

class T1611():
    task_1(True)

class T1711():
    def task1():
        welcome()
        welcome()

    def task2():
        greet("Анна")
        greet("Иван")
        greet("Мария")

    def task3():
        square(4)
        square(9)

    def task4():
        rectangle_area(5, 8)
        rectangle_area(3, 7)

    def task5():
        convert_minutes(int(input()))

class T1911():
    def task1():
        print(double(int(input())))

    def task2():
        print(average(4, 5, 9))

    def task3():
        print(is_even(int(input())))

    def task4():
        print(max_of_two(int(input()), int(input())))

    def task5():
        to_minutes(int(input()), int(input()))

class T2311():
    def task1(x, y):
        power(x, y)

    def task2(num):
        root(num)

class T2411():
    def task1(r):
        circle(r)

    def task2(s):
        paint(s)

    def task3(a, b):
        distance(a, b)

class T2611():
    def task1():
        print(random())

    def task2():
        print(randint(10, 20))

    def task3():
        dice()

    def task4(lst=["яболко", "банан", "киви", "ананас", "груша"]):
        print(choice(lst))

    def task5():
        coin()

class T3011():
    def task1(lst=[-15, -10, -1, 0, 3, 8, 10]):
        print(mean(lst), median(lst), mode(lst))

    def task2(lst=[]):
        for i in range(14):
            lst.append(int(input()))
        print(mean(lst), median(lst), mode(lst))

class T0112():
    def task1():
        road_time()

    def task2():
        sleep_time()

class T0312():
    def task1():
        print(datetime.now())

    def task2():
        print(f"Сейчас {datetime.now().year} год {datetime.now().month} месяц {datetime.now().day} число")

    def task3():
        print(f"Сейчас {datetime.now().hour} часов {datetime.now().minute} минут {datetime.now().second} секунд {datetime.now().microsecond} микросекунд")

class T0412():
    def task1():
        print(datetime.now().strftime("Сегодня %d.-.%m.-.%Y"), datetime.now().strftime("Время %H::%M::%S"), sep="\n")

    def task2(days):
        print(f"Через {days} {("день" if days == 1 else "дня" if days < 5 else "дней") if days % 100 < 20 else ("день" if days % 10 == 1 else "дня" if days % 10 < 5 else "дней")} будет {date.today() + timedelta(days=days)}")

    def task3(date):
        print(f"Осталось {(date - datetime.now().date()).days} {("день" if (date - datetime.now().date()).days == 1 else "дня" if (date - datetime.now().date()).days < 5 else "дней") if (date - datetime.now().date()).days % 100 < 20 else ("день" if (date - datetime.now().date()).days % 10 == 1 else "дня" if (date - datetime.now().date()).days % 10 < 5 else "дней")}" if date > datetime.now().date() else "Данный день сегодня" if date == datetime.now().date() else "Данный день прошёл")

    def task4(date1, date2):
        print(f"Разница: {int(fabs((date1 - date2).days))} {("день" if int(fabs((date1 - date2).days)) == 1 else "дня" if int(fabs((date1 - date2).days)) < 5 else "дней") if int(fabs((date1 - date2).days)) % 100 < 20 else ("день" if int(fabs((date1 - date2).days)) % 10 == 1 else "дня" if int(fabs((date1 - date2).days)) % 10 < 5 else "дней")}")

    def task5(date):
        years = datetime.now().year - date.year
        months = datetime.now().month - date.month
        days = datetime.now().day - date.day
        if days < 0:
            months -= 1
            days += (datetime.now().date() - datetime.date(datetime.now().year if datetime.now().month != 1 else datetime.now().year - 1, datetime.now().month - 1, datetime.now().days)).days
        if months < 0:
            years -= 1
            months += 12
        print(f"Данная дата была {years} {("год" if years == 1 else "года" if years < 5 else "лет") if years % 100 < 20 else ("год" if years % 10 == 1 else "года" if years % 10 < 5 else "лет")}, {months} {"месяц" if months == 1 else "месяца" if months < 5 else "месяцев"} и {days} {("день" if days == 1 else "дня" if days < 5 else "дней") if days % 100 < 20 else ("день" if days % 10 == 1 else "дня" if days % 10 < 5 else "дней")} назад")

class T0712():
    def task1():
        window = Tk()
        window.title("07.12.2026")
        window.geometry("400x300")
        Label(window, text="Бударин\nМаксим\nИИ-12/9").pack()
        window.mainloop()

class T0812():
    def task1_click():
        global button_label
        print("Кнопка нажата!")
        button_label.config(text="Кнопка была нажата")
    def task1_click2():
        print("Кнопка 2 нажата!")
        button_label.config(text="Нажми на меня")
    def task1():
        window = Tk()
        window.title("08.12.2026")
        window.geometry("400x800")
        window.config(background="indian red")
        Label(window, text="The Great Текст", background="white", foreground="red", font=("Papyrus", 32)).pack(pady=20)
        Label(window, text="Бударин\nМаксим\nИИ-12/9", background="black", foreground="blue", font=("Comic sans", 20)).pack(pady=40)
        button_label = Button(window, text="Нажми на меня", font=("Arial", 26), command=T0812.task1_click)
        button_label.pack(pady=20)
        Button(window, text="RESET", font=("Comic sans", 26), command=T0812.task1_click2).pack()
        window.mainloop()

class T1012():
    def task1():
        otkryvashka.run(["python", "TK/t1012.py"])
